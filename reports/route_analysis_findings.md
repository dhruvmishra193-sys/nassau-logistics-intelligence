# \# Factory-to-Customer Route Analysis

# 

# \## 1. Analysis Summary

# 

# \- Total Factory-Customer Routes: 1,278

# \- Total Records Analyzed: 10,194

# \- Unique Products: 15

# \- Mapped Products: 15

# \- Unmapped Products: 0

# 

# \## 2. Analysis Dimensions

# 

# The route analysis groups records using:

# 

# \- Factory

# \- Country/Region

# \- State/Province

# \- City

# 

# The following metrics are calculated for each route:

# 

# \- Total Records

# \- Unique Orders

# \- Unique Customers

# \- Total Sales

# \- Total Gross Profit

# 

# \## 3. Country-wise Route Summary

# 

# | Country | Total Records | Total Sales | Gross Profit |

# |---|---:|---:|---:|

# | United States | 9,994 | $138,830.34 | $91,508.23 |

# | Canada | 200 | $2,953.29 | $1,934.57 |

# | \*\*Total\*\* | \*\*10,194\*\* | \*\*$141,783.63\*\* | \*\*$93,442.80\*\* |

# 

# \## 4. Key Findings

# 

# The highest-sales routes identified were:

# 

# | Factory | Destination | Records | Sales |

# |---|---|---:|---:|

# | Lot's O' Nuts | New York City, USA | 533 | $7,184.18 |

# | Lot's O' Nuts | Los Angeles, USA | 405 | $5,473.75 |

# | Wicked Choccy's | Los Angeles, USA | 322 | $4,439.50 |

# | Wicked Choccy's | New York City, USA | 342 | $4,344.50 |

# | Lot's O' Nuts | Philadelphia, USA | 301 | $3,948.79 |

# 

# New York City and Los Angeles appear prominently among the highest-sales routes.

# 

# \## 5. Data Validation

# 

# The route summary was reconciled against the original dataset.

# 

# \- Total route records: 10,194

# \- Total sales: $141,783.63

# \- Total gross profit: $93,442.80

# \- Product mapping coverage: 100%

# \- Unmapped products: 0

# 

# All record counts and financial totals match the source dataset.

# 

# \## 6. Data Limitation

# 

# This analysis measures route-level sales, orders, customer activity and gross profit.

# 

# It does not establish actual delivery speed, shipping delays or transportation efficiency.

# 

# The source dataset contains unusually high shipping lead times across all records. Therefore, delivery-performance conclusions remain restricted pending clarification of the original date values.

# 

# \## 7. Output File

# 

# Generated file:

# 

# `data/processed/factory\_customer\_route\_summary.csv`

# 

# \## 8. Conclusion

# 

# The route analysis successfully identifies 1,278 factory-to-customer geographic combinations across the United States and Canada.

# 

# The results provide a foundation for evaluating geographic sales distribution, factory market coverage and customer activity.

# 

# Actual shipping efficiency and delivery performance require reliable and verified shipping date information.

