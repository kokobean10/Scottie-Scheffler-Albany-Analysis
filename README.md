# Scottie's Dominance in the Bahamas
### Albany Golf Club | Performance Analytics

## Project Overview

This independent data analytics project examines Scottie Scheffler's performance at Albany Golf Club in the Bahamas. The objective is to identify which performance metrics distinguish Scheffler from his competitors and explore the relationship between strokes-gained statistics and top-five finishes.

As a Business Analytics graduate from the University of North Texas, I developed this project to combine my interest in golf with my skills in data analysis, statistical modeling, and data visualization.

## Power BI Dashboard

![Albany Golf Club Performance Dashboard](Dashboard.png)

## Research Questions

- How does Scottie Scheffler's performance compare with other selected golfers at Albany Golf Club?
- Which strokes-gained categories represent his greatest competitive advantages?
- Which performance metrics have the strongest correlations with top-five finish rates?
- How might Albany's course characteristics relate to these findings?

## Tools and Technologies

| Tool | Application |
|---|---|
| Microsoft Excel | Data preparation |
| Python | Data analysis |
| Pandas | Data manipulation and statistical analysis |
| Power BI | Dashboard development and visualization |
| DAX | KPI calculations |
| VS Code | Python development |

## Dataset

The data was obtained from DataGolf's True Strokes Gained Query Tool and includes 20 selected professional golfers who competed at Albany Golf Club and performed well there with Top 5 finishes.

Variables include:

- Events and rounds played
- Tournament wins
- Top-five and top-ten finishes
- Strokes gained putting
- Strokes gained around the green
- Strokes gained approach
- Strokes gained off the tee
- Strokes gained tee to green
- Total strokes gained

## Methodology

1. Prepared and organized the dataset using Excel.
2. Imported the dataset into Python using Pandas.
3. Calculated average strokes-gained statistics for the selected comparison players.
4. Compared Scheffler's performance against the comparison-player averages.
5. Calculated top-five finish rates.
6. Conducted Pearson correlation analysis to identify relationships between performance metrics and top-five finish rates.
7. Developed a Power BI dashboard to communicate the results.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Tournament Wins | 3 |
| Win Rate | 50% |
| Top-Five Finish Rate | 100% |
| SG Advantage per Round | +2.245 |

## Comparative Analysis

| Performance Metric | Scheffler | Comparison Average | Difference |
|---|---:|---:|---:|
| Putting | 1.132 | 0.308 | +0.824 |
| Around the Green | 0.312 | 0.346 | -0.034 |
| Approach | 1.476 | 0.691 | +0.785 |
| Off the Tee | 1.425 | 0.482 | +0.943 |
| Tee to Green | 3.205 | 1.509 | +1.696 |
| Total Strokes Gained | 4.078 | 1.833 | +2.245 |

## Correlation Analysis

Pearson correlation was used to evaluate the relationship between individual strokes-gained categories and top-five finish rates.

| Performance Metric | Correlation |
|---|---:|
| Off the Tee | 0.446 |
| Approach | 0.426 |
| Around the Green | -0.012 |
| Putting | -0.082 |

Driving and approach performance demonstrated the strongest positive relationships with top-five finish rates within the selected sample.

## Key Analytical Findings

### Driving Dominance

Scheffler gains approximately 0.943 additional strokes per round off the tee compared with the selected comparison players.

### Approach Play Advantage

Scheffler outperforms the comparison-player average by 0.785 strokes per round on approach shots.

### Performance Alignment

Driving and approach play are the two individual performance metrics most strongly associated with top-five finishes in the selected sample, aligning with two of Scheffler's greatest strengths.

## Albany Golf Club: Course Context

Designed by Ernie Els, Albany Golf Club features a links-style layout, coastal winds, strategic bunkering, and five par-five holes.

These characteristics provide context for exploring the potential importance of driving performance, approach accuracy, and distance control.

## Limitations

- The dataset contains only 20 selected golfers rather than the entire historical field.
- Players have different numbers of tournament appearances.
- Detailed strokes-gained data coverage varies across players.
- Comparison-player averages are unweighted.
- Correlation does not establish causation.
- The analysis does not establish that Albany uniquely rewards particular skills compared with other courses.

## Conclusion

Scottie Scheffler's performance at Albany Golf Club is distinguished by strong driving, approach play, and overall strokes-gained statistics.

The analysis demonstrates how comparative statistics, correlation analysis, and interactive data visualization can be used to identify performance patterns and communicate meaningful insights.

## Data Sources

- DataGolf: https://datagolf.com/true-sg-query
- Albany Bahamas: https://www.albanybahamas.com/

Data accessed December 2026.

## Author

**Kobe Jones**

Business Analytics Graduate | University of North Texas

Interested in data analytics, business intelligence, and data-driven decision-making.

LinkedIn: https://www.linkedin.com/in/kobe-jones-b0986a1b9/
