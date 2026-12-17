
# Data Quality Investigation Notes

## Issue 1: Shipping Date Anomaly

### Observation
The original dataset contains Order Dates
ranging from 2024 to 2025 and Ship Dates
ranging from 2026 to 2030.

### Investigation Results
- Total records: 10,194
- Missing Order Dates: 0
- Missing Ship Dates: 0
- Negative lead times: 0
- Average lead time: 1,320.84 days
- Minimum lead time: 904 days
- Maximum lead time: 1,642 days

### Data Quality Assessment
The shipping date values are present in the
original supplied dataset. However, the
resulting lead times are unusually high and
require clarification from the data provider.

### Handling Decision
- Preserve all original date values.
- Do not manually modify dates.
- Flag shipping lead-time metrics as unreliable.
- Exclude delivery-performance conclusions
  until the date issue is verified.
- Continue independent sales, profit,
  product, factory and geographic analysis.

### Impact on Assignment Objectives

The date anomaly affects the reliability of
shipping performance and delay analysis.

The following analyses can proceed:
- Factory-to-customer route mapping
- Order volume analysis
- Regional and state-level analysis
- Product and factory performance
- Sales and gross profit analysis

The following analyses are temporarily restricted:
- Shipping delay analysis
- Ship mode delivery performance
- Actual delivery efficiency comparisons

These restrictions will remain until the
shipping date issue is clarified.

### Status
Pending source clarification.
