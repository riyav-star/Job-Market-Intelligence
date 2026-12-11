# Result Tables

## Table 1. Salary Statistics

| Statistic | Value |
| --- | --- |
| Number of Postings | 35,604 |
| Mean (USD) | 96,605 |
| Standard Deviation (USD) | 60,965 |
| Minimum (USD) | 10,000 |
| 25th Percentile (USD) | 52,000 |
| Median (USD) | 82,500 |
| 75th Percentile (USD) | 125,000 |
| Maximum (USD) | 960,000 |
| Skewness | 2.722 |
| Skewness of Log Salary | 0.123 |
| Kruskal-Wallis H (Experience Level) | 8,504 |
| Kruskal-Wallis p-Value (Experience Level) | < 0.001 |
| Epsilon Squared (Experience Level) | 0.308 |

## Table 2. Model Comparison by Data Version (Average Across Splits)

| Data Version | Model | Mean Absolute Error (USD) | Root Mean Squared Error (USD) | R² |
| --- | --- | --- | --- | --- |
| Original | Median Baseline | 42,846 | 62,503 | -0.0547 |
| Original | Ridge Regression | 24,006 | 38,252 | 0.6049 |
| Original | Random Forest | 23,514 | 39,188 | 0.5852 |
| Original | XGBoost | 24,949 | 39,489 | 0.5787 |
| Duplicates removed | Median Baseline | 42,847 | 62,467 | -0.0535 |
| Duplicates removed | Ridge Regression | 23,999 | 38,112 | 0.6077 |
| Duplicates removed | Random Forest | 23,599 | 39,195 | 0.5849 |
| Duplicates removed | XGBoost | 25,002 | 39,283 | 0.5830 |
| Companies standardized | Median Baseline | 42,846 | 62,503 | -0.0547 |
| Companies standardized | Ridge Regression | 24,007 | 38,252 | 0.6049 |
| Companies standardized | Random Forest | 23,503 | 39,241 | 0.5841 |
| Companies standardized | XGBoost | 24,974 | 39,434 | 0.5799 |
| Skills standardized | Median Baseline | 42,846 | 62,503 | -0.0547 |
| Skills standardized | Ridge Regression | 23,981 | 38,242 | 0.6051 |
| Skills standardized | Random Forest | 23,510 | 39,215 | 0.5846 |
| Skills standardized | XGBoost | 25,016 | 39,558 | 0.5773 |
| All three | Median Baseline | 42,847 | 62,467 | -0.0535 |
| All three | Ridge Regression | 23,977 | 38,100 | 0.6079 |
| All three | Random Forest | 23,622 | 39,177 | 0.5853 |
| All three | XGBoost | 24,981 | 39,275 | 0.5832 |

## Table 3. Model Results by Random Seed

| Random Seed | Data Version | Model | Mean Absolute Error (USD) | Root Mean Squared Error (USD) | R² |
| --- | --- | --- | --- | --- | --- |
| 42 | Original | Median Baseline | 43,307 | 62,776 | -0.0628 |
| 42 | Original | Ridge Regression | 23,916 | 38,626 | 0.5976 |
| 42 | Original | Random Forest | 23,863 | 40,251 | 0.5631 |
| 42 | Original | XGBoost | 25,251 | 40,614 | 0.5551 |
| 42 | Duplicates removed | Median Baseline | 43,307 | 62,776 | -0.0628 |
| 42 | Duplicates removed | Ridge Regression | 24,043 | 38,756 | 0.5949 |
| 42 | Duplicates removed | Random Forest | 23,924 | 40,332 | 0.5613 |
| 42 | Duplicates removed | XGBoost | 25,267 | 40,412 | 0.5595 |
| 42 | Companies standardized | Median Baseline | 43,307 | 62,776 | -0.0628 |
| 42 | Companies standardized | Ridge Regression | 23,919 | 38,626 | 0.5976 |
| 42 | Companies standardized | Random Forest | 23,731 | 40,144 | 0.5654 |
| 42 | Companies standardized | XGBoost | 25,237 | 40,428 | 0.5592 |
| 42 | Skills standardized | Median Baseline | 43,307 | 62,776 | -0.0628 |
| 42 | Skills standardized | Ridge Regression | 23,908 | 38,629 | 0.5976 |
| 42 | Skills standardized | Random Forest | 23,745 | 40,123 | 0.5658 |
| 42 | Skills standardized | XGBoost | 25,163 | 40,555 | 0.5564 |
| 42 | All three | Median Baseline | 43,307 | 62,776 | -0.0628 |
| 42 | All three | Ridge Regression | 24,040 | 38,757 | 0.5949 |
| 42 | All three | Random Forest | 23,915 | 40,264 | 0.5628 |
| 42 | All three | XGBoost | 25,166 | 40,323 | 0.5615 |
| 7 | Original | Median Baseline | 42,569 | 62,311 | -0.0506 |
| 7 | Original | Ridge Regression | 24,029 | 37,494 | 0.6196 |
| 7 | Original | Random Forest | 23,234 | 37,968 | 0.6099 |
| 7 | Original | XGBoost | 24,779 | 38,001 | 0.6092 |
| 7 | Duplicates removed | Median Baseline | 42,569 | 62,311 | -0.0506 |
| 7 | Duplicates removed | Ridge Regression | 23,885 | 36,933 | 0.6309 |
| 7 | Duplicates removed | Random Forest | 23,259 | 37,687 | 0.6157 |
| 7 | Duplicates removed | XGBoost | 24,764 | 37,490 | 0.6197 |
| 7 | Companies standardized | Median Baseline | 42,569 | 62,311 | -0.0506 |
| 7 | Companies standardized | Ridge Regression | 24,030 | 37,493 | 0.6196 |
| 7 | Companies standardized | Random Forest | 23,270 | 38,084 | 0.6075 |
| 7 | Companies standardized | XGBoost | 24,727 | 37,993 | 0.6094 |
| 7 | Skills standardized | Median Baseline | 42,569 | 62,311 | -0.0506 |
| 7 | Skills standardized | Ridge Regression | 24,028 | 37,514 | 0.6192 |
| 7 | Skills standardized | Random Forest | 23,272 | 38,052 | 0.6082 |
| 7 | Skills standardized | XGBoost | 24,831 | 38,070 | 0.6078 |
| 7 | All three | Median Baseline | 42,569 | 62,311 | -0.0506 |
| 7 | All three | Ridge Regression | 23,889 | 36,948 | 0.6306 |
| 7 | All three | Random Forest | 23,270 | 37,601 | 0.6174 |
| 7 | All three | XGBoost | 24,724 | 37,548 | 0.6185 |
| 2,024 | Original | Median Baseline | 42,660 | 62,422 | -0.0507 |
| 2,024 | Original | Ridge Regression | 24,072 | 38,637 | 0.5975 |
| 2,024 | Original | Random Forest | 23,444 | 39,346 | 0.5826 |
| 2,024 | Original | XGBoost | 24,817 | 39,853 | 0.5717 |
| 2,024 | Duplicates removed | Median Baseline | 42,666 | 62,314 | -0.0471 |
| 2,024 | Duplicates removed | Ridge Regression | 24,070 | 38,649 | 0.5972 |
| 2,024 | Duplicates removed | Random Forest | 23,616 | 39,566 | 0.5779 |
| 2,024 | Duplicates removed | XGBoost | 24,977 | 39,947 | 0.5697 |
| 2,024 | Companies standardized | Median Baseline | 42,660 | 62,422 | -0.0507 |
| 2,024 | Companies standardized | Ridge Regression | 24,072 | 38,638 | 0.5974 |
| 2,024 | Companies standardized | Random Forest | 23,510 | 39,494 | 0.5794 |
| 2,024 | Companies standardized | XGBoost | 24,959 | 39,881 | 0.5711 |
| 2,024 | Skills standardized | Median Baseline | 42,660 | 62,422 | -0.0507 |
| 2,024 | Skills standardized | Ridge Regression | 24,006 | 38,581 | 0.5986 |
| 2,024 | Skills standardized | Random Forest | 23,513 | 39,471 | 0.5799 |
| 2,024 | Skills standardized | XGBoost | 25,054 | 40,048 | 0.5675 |
| 2,024 | All three | Median Baseline | 42,666 | 62,314 | -0.0471 |
| 2,024 | All three | Ridge Regression | 24,003 | 38,594 | 0.5984 |
| 2,024 | All three | Random Forest | 23,681 | 39,665 | 0.5758 |
| 2,024 | All three | XGBoost | 25,054 | 39,953 | 0.5696 |

## Table 4. Feature Ablation (XGBoost)

| Feature Removed | Mean Absolute Error (USD) | Root Mean Squared Error (USD) | R² |
| --- | --- | --- | --- |
| None | 24,981 | 39,275 | 0.5832 |
| Job Title | 30,436 | 45,355 | 0.4445 |
| Location | 25,417 | 39,656 | 0.5750 |
| Experience Level | 25,539 | 40,028 | 0.5671 |
| Company | 25,442 | 40,473 | 0.5576 |
| Skills | 25,256 | 39,628 | 0.5756 |

## Table 5. Random Forest Errors by Salary Band

| Salary Band | Number of Postings | Mean Absolute Error (USD) | Mean Error (USD) |
| --- | --- | --- | --- |
| under $50k | 1,606 | 16,824 | 16,376 |
| $50k-100k | 2,669 | 17,511 | 10,914 |
| $100k-150k | 1,651 | 20,137 | -6,246 |
| $150k-200k | 661 | 35,739 | -31,572 |
| over $200k | 339 | 97,347 | -95,688 |

## Table 6. Random Forest Errors by Experience Level

| Experience Level | Number of Postings | Mean Absolute Error (USD) | Mean Error (USD) |
| --- | --- | --- | --- |
| associate | 737 | 19,916 | 1,311 |
| director | 237 | 37,796 | -5,249 |
| entry level | 1,739 | 15,587 | -150 |
| executive | 70 | 61,581 | -13,706 |
| internship | 73 | 13,818 | 6,286 |
| mid-senior level | 2,489 | 26,261 | -1,741 |
| unknown | 1,579 | 26,676 | -1,763 |

## Table 7. Salary Percentiles by Experience Level

| Experience Level | Number of Postings | 25th Percentile (USD) | Median (USD) | 75th Percentile (USD) |
| --- | --- | --- | --- | --- |
| Executive | 381 | 140,000 | 195,000 | 250,000 |
| Director | 1,264 | 130,928 | 167,500 | 205,000 |
| Mid-Senior level | 12,752 | 76,839 | 108,160 | 140,400 |
| Unknown | 8,004 | 52,000 | 78,000 | 120,000 |
| Associate | 3,807 | 56,600 | 74,994 | 99,000 |
| Entry level | 9,031 | 40,560 | 52,500 | 77,500 |
| Internship | 365 | 41,600 | 48,880 | 58,417 |

## Table 8. Salary Premium by Skill

| Skill | Number of Postings | Median Salary (USD) | Premium Over Overall Median (USD) |
| --- | --- | --- | --- |
| machine learning | 770 | 162,880 | 80,380 |
| artificial intelligence | 1,183 | 150,000 | 67,500 |
| c++ | 421 | 150,000 | 67,500 |
| kubernetes | 350 | 150,000 | 67,500 |
| google cloud | 371 | 147,424 | 64,924 |
| docker | 309 | 145,600 | 63,100 |
| aws | 918 | 145,000 | 62,500 |
| react | 323 | 145,000 | 62,500 |
| java | 666 | 144,560 | 62,060 |
| python | 1,388 | 140,000 | 57,500 |

## Table 9. Most Common Skill Pairs

| First Skill | Second Skill | Number of Postings |
| --- | --- | --- |
| excel | project management | 2,325 |
| python | sql | 1,974 |
| aws | azure | 1,393 |
| aws | python | 1,387 |
| artificial intelligence | machine learning | 1,383 |
| data analysis | excel | 1,298 |
| agile | sql | 1,288 |
| java | python | 1,203 |
| agile | project management | 1,137 |
| agile | java | 1,110 |

## Table 10. Top-Paying Companies by Experience Level

| Experience Level | Rank | Company | Number of Postings | Average Salary (USD) |
| --- | --- | --- | --- | --- |
| Associate | 1 | lewis brisbois | 13 | 154,615 |
| Associate | 2 | coda search│staffing | 11 | 141,542 |
| Associate | 3 | northrop grumman | 16 | 131,753 |
| Director | 1 | merck | 16 | 229,444 |
| Director | 2 | visa | 19 | 209,854 |
| Director | 3 | swooped | 11 | 194,677 |
| Entry level | 1 | open systems technologies | 50 | 137,680 |
| Entry level | 2 | bae systems | 17 | 129,462 |
| Entry level | 3 | softworld a kelly | 10 | 125,840 |
| Internship | 1 | safelite | 34 | 54,462 |
| Mid-Senior level | 1 | goliath partners | 11 | 497,727 |
| Mid-Senior level | 2 | dental care alliance | 21 | 353,422 |
| Mid-Senior level | 3 | health ecareers | 11 | 337,246 |

## Table 11. Duplicate Posting Candidates

| Job Title | Company | Location | Copies |
| --- | --- | --- | --- |
| line cook | barcadia bar and grill | new orleans, la | 30 |
| certified nursing assistant - oak forest health & rehab center | liberty healthcare and rehabilitation services | winston-salem, nc | 28 |
| teacher-science | harmony public schools | greater houston | 26 |
| teacher-special education | harmony public schools | dallas-fort worth metroplex | 26 |
| global account manager | cogent communications | herndon, va | 25 |
| senior software engineer | codemonk | united states | 25 |
| technical lead | codemonk | united states | 25 |
| teacher-special education | harmony public schools | greater houston | 20 |
| server | barcadia bar and grill | new orleans, la | 19 |
| volunteer: caring and being compassionate makes a difference! come volunteer!! | residential home health and residential hospice | detroit, mi | 19 |

## Table 12. Company Name Variants

| Standardized Name | Number of Variants | Original Names |
| --- | --- | --- |
| abacus group | 2 | Abacus Group \| Abacus Group, LLC |
| andersen | 2 | Andersen \| Andersen Corporation |
| arc industries | 2 | ARC Industries \| ARC Industries, Inc |
| ari | 2 | ARI \| ARi |
| avance consulting | 2 | AVANCE CONSULTING \| Avance Consulting |
| binary tech consulting | 2 | Binary Tech Consulting Corp \| Binary Tech Consulting Corp., |
| centene | 2 | Centene \| Centene Corporation |
| coast | 2 | Coast \| Coast Incorporated |
| coherent | 2 | Coherent \| Coherent Corp. |
| confidential | 2 | Confidential \| Confidential Company |
