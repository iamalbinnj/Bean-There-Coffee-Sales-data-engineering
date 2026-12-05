# Bean There Coffee ETL
## Data Exploration & Profiling Report

**Dataset:** Coffee Sales Transactions  
**Records:** 8,050  
**Columns:** 10  
**Period:** March 1, 2025 to August 30, 2025

---

## 1. Dataset Overview

The dataset contains 8,050 transaction records across 10 columns.

| Column | Data type | Non-null records |
|---|---|---:|
| transaction_id | String | 8,050 |
| timestamp | String | 8,050 |
| store | String | 8,050 |
| product | String | 8,050 |
| category | String | 8,050 |
| size | String | 6,019 |
| unit_price | Float | 8,050 |
| quantity | Integer | 8,050 |
| payment_method | String | 8,050 |
| discount_code | String | 1,685 |

## 2. Missing Value Analysis

Two columns contain missing values.

| Column | Missing records |
|---|---:|
| size | 2,031 |
| discount_code | 6,365 |

**Findings:**
- Missing `size` values occur in Bagel, Blueberry Muffin, Bottled Water and Croissant records.
- Missing `discount_code` values may indicate transactions without discounts.
- No missing values were found in the other eight columns.

**Proposed treatment:**
- Investigate whether missing sizes mean not applicable.
- Preserve missing discount codes as NULL until their meaning is confirmed.

## 3. Duplicate Analysis

| Check | Result |
|---|---:|
| Total duplicate rows | 50 |
| Unique transaction IDs | 8,000 |
| Duplicate transaction IDs | 50 |
| Transaction IDs appearing once | 7,950 |
| Transaction IDs appearing twice | 50 |

The repeated transaction IDs have matching values across the other investigated fields.

**Proposed treatment:** Investigate and confirm exact duplicate records before removing them.

## 4. Store Name Inconsistencies

The dataset contains multiple representations of some store names.

Examples:
- `Campus`, `CAMPUS`, `campus`
- `Downtown`, `Downtown `, `downtown`
- `Airport`, `airport`

Other names include `Down Town`, `Campus Store` and `Airport T2`.

**Proposed treatment:**
- Standardize capitalization and unnecessary whitespace.
- Consolidate obvious variations.
- Keep potentially separate locations distinct until confirmed.

## 5. Timestamp Validation

- All 8,050 timestamps have the same 19-character format.
- Successfully converted timestamps into datetime format.
- No invalid or missing timestamps were found.
- Earliest timestamp: March 1, 2025.
- Latest timestamp: August 30, 2025.
- Transactions exist across all 183 days in the period.

**Proposed treatment:** Use a consistent datetime data type during transformation and loading.

## 6. Numeric Data Validation

### Negative quantities

A total of 70 records contain negative quantities.

| Quantity | Records |
|---:|---:|
| -1 | 37 |
| -2 | 19 |
| -3 | 9 |
| -4 | 5 |
| **Total** | **70** |

**Correction rule:** Where a negative sign is confirmed to be an incorrect data-entry sign, convert the quantity to its positive equivalent.

For example:
- `-1` → `1`
- `-2` → `2`
- `-3` → `3`
- `-4` → `4`

Only verified records should be corrected. Preserve the original raw data.

### Zero unit prices

- 40 records have a unit price of zero.
- No negative unit prices were found.
- All 40 zero-price records matched an existing product price reference based on store, product, category and size.

**Finding:** A reference price exists for these records, but the reason for the zero price is not confirmed.

**Proposed treatment:** Preserve zero prices until their business meaning is established. Do not automatically replace them with reference prices.

## 7. Product and Category Validation

The product-to-category mapping was examined.

Each observed product maps to one category:

- Coffee products → Coffee
- Tea products → Tea
- Bakery products → Bakery
- Bottled Water → Other

No conflicting product-category mappings were found.

**Finding:** The observed product-category relationships appear consistent.

## 8. Price Reference Analysis

Created a product price reference using existing records with positive unit prices.

- Unique observed price combinations: 295.
- No price variation was found for the same store, product, category and size combination.
- All 40 zero-price records had matching reference combinations.

The reference can support future validation, but it should not be treated as an authoritative price list without business confirmation.

---

## 9. Summary of Findings

| Issue | Records | Proposed action |
|---|---:|---|
| Missing size | 2,031 | Investigate applicability |
| Missing discount code | 6,365 | Preserve as NULL |
| Duplicate rows | 50 | Confirm before removal |
| Negative quantities | 70 | Correct confirmed sign errors |
| Zero unit prices | 40 | Preserve and investigate |
| Store name variations | Multiple | Standardize carefully |
| Invalid timestamps | 0 | No correction required |
| Negative unit prices | 0 | No correction required |
| Conflicting product categories | 0 | No correction required |