# Demo video outline (about 5 minutes)
1. Problem and KPIs  2. Data and quality report  3. Run Python  4. Oracle views and queries
5. Python vs Oracle comparison  6. Dashboard  7. Insights and limitations

# Likely viva questions
- **Why a.item_id < b.item_id?** Avoids pairing an item with itself and counting a pair twice.
- **Confidence vs lift?** Confidence ignores how popular B is; lift corrects for it.
- **Is confidence symmetric?** No. Support and lift are.
- **Why a minimum count of 50?** Rare pairs can show high lift by chance.
- **What does lift below 1 mean?** Bought together less often than expected if independent.
