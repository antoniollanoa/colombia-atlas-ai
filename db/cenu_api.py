import time

import polars as pl
import requests


BASE_URL = "https://censoeconomiconacionalurbano.dane.gov.co/backend"
MODULE = "sectoral_reference_2023"
BATCH_SIZE = 50


def fetch_business_statistics():

    records = []
    municipality_ids = []
    expected_counts = {}
    returned_ids = set()
    unavailable = []
    mismatches = []
    null_counts = 0

    start = time.perf_counter()

    with requests.Session() as session:

        # 1. Retrieve available geographic areas

        response = session.get(
            BASE_URL + "/api/v1/geography/departments-municipalities",
            params={"module": MODULE},
            timeout=60
        )

        response.raise_for_status()

        geography = response.json()

        for department in geography["departments"]:
            for municipality in department["municipalities"]:

                if municipality["economic_units_count"] is not None:

                    code = municipality["id"]

                    municipality_ids.append(code)

                    expected_counts[code] = municipality[
                        "economic_units_count"
                    ]

        print("Available geographic areas:", len(municipality_ids))

        # 2. Retrieve industry statistics in batches

        for i in range(0, len(municipality_ids), BATCH_SIZE):

            batch = municipality_ids[i:i + BATCH_SIZE]

            payload = {
                "module": MODULE,
                "variables": ["ciiu_group"],
                "variable_filters": {
                    "municipality_ids": batch
                }
            }

            response = session.post(
                BASE_URL + "/api/v1/structural/general",
                json=payload,
                timeout=60
            )

            response.raise_for_status()

            results = response.json().get("municipios") or {}

            if set(results) != set(batch):
                raise ValueError(
                    "API response does not match requested municipalities."
                )

            for code, municipality in results.items():

                returned_ids.add(code)

                if municipality is None:
                    unavailable.append(code)
                    continue

                variables = municipality.get("variables") or {}
                industry = variables.get("ciiu_group") or {}
                values = industry.get("values") or []

                if not values:
                    unavailable.append(code)
                    continue

                municipality_total = 0

                for item in values:

                    if item.get("conteo") is None:
                        null_counts += 1
                        continue

                    records.append({
                        "municipality_code": code,
                        "ciiu_group": item["codigo"],
                        "economic_units": item["conteo"]
                    })

                    municipality_total += item["conteo"]

                if municipality_total != expected_counts[code]:
                    mismatches.append(code)

            print(
                "Batch", i // BATCH_SIZE + 1,
                "| Municipalities returned:", len(results),
                "| Accumulated records:", len(records)
            )

            time.sleep(1)

    # 3. Create the business statistics DataFrame

    business_statistics = pl.DataFrame(
        records,
        schema={
            "municipality_code": pl.String,
            "ciiu_group": pl.String,
            "economic_units": pl.UInt32
        }
    )

    # 4. Reconcile economic unit totals

    unavailable_units = 0

    for code in unavailable:
        unavailable_units += expected_counts[code]

    expected_total = sum(expected_counts.values())
    adjusted_total = expected_total - unavailable_units

    actual_total = business_statistics["economic_units"].sum()

    unique_combinations = business_statistics.select(
        "municipality_code",
        "ciiu_group"
    ).unique().height

    # 5. Validate the retrieved data

    assert business_statistics.height > 0

    assert len(municipality_ids) == len(set(municipality_ids))

    assert returned_ids == set(municipality_ids)

    assert unique_combinations == business_statistics.height

    assert len(mismatches) == 0

    assert null_counts == 0

    assert actual_total == adjusted_total

    assert business_statistics["economic_units"].min() > 0

    for column in business_statistics.columns:
        assert business_statistics[column].null_count() == 0

    # 6. Print retrieval summary

    print("\n--- DANE API RETRIEVAL SUMMARY ---")

    print("Retrieval time:",
          round(time.perf_counter() - start, 2))

    print("Geographic areas requested:",
          len(municipality_ids))

    print("Geographic areas with industry data:",
          business_statistics["municipality_code"].n_unique())

    print("Unavailable geographic areas:",
          len(unavailable))

    print("Unavailable municipality codes:",
          unavailable)

    print("Unavailable economic units:",
          unavailable_units)

    print("Industry groups:",
          business_statistics["ciiu_group"].n_unique())

    print("Business statistics records:",
          business_statistics.height)

    print("Expected economic units:",
          expected_total)

    print("Adjusted expected economic units:",
          adjusted_total)

    print("Retrieved economic units:",
          actual_total)

    print("Remaining difference:",
          adjusted_total - actual_total)

    print("All API validation checks passed.")

    return business_statistics