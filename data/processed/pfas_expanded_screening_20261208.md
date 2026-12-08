# Expanded PFAS screening (2026-12-08; exploratory, not manuscript replacement)
Scope: intersect all ten chemicals evaluated in EPA 2024 freshwater final criteria/benchmark documents with Stockholm Convention listing decisions through 2025, using uploaded indicative list SC001 and treaty definition. Units are µg/L for water-column concentrations. No new toxicity estimates.
|Chemical|CAS (acid)|Decision/group|SC001 Table 1 row|Empirical species|Empirical genera|Empirical MDR /8|Combined MDR /8|Acute µg/L|Chronic µg/L|Output|
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
|PFOS|1763-23-1|2009 B, PFOS|PFOS listing sheet|29|20|8|8|71|0.25|criteria|
|PFOA|335-67-1|2019 A, PFOA|8|27|19|8|8|3100|100|criteria|
|PFHxS|355-46-4|2022 A, PFHxS|646|3|2|2|6|210|NA|benchmark|
|PFNA|375-95-1|2025 A decision, LC-PFCAs|74|3|3|2|8|650|NA|benchmark|
|PFDA|335-76-2|2025 A decision, LC-PFCAs|75|5|4|3|8|500|NA|benchmark|
|8:2 FTUCA|70887-84-2|2019 A, PFOA-related|144|2|2|2|8|37|NA|benchmark|
|7:3 FTCA|812-70-4|2019 A, PFOA-related|147|2|2|2|8|12|NA|benchmark|
|PFBA|375-22-4|not identified in scope|none|5|4|3|8|5300|NA|benchmark; excluded|
|PFHxA|307-24-4|not identified in scope|none|4|3|3|8|4800|NA|benchmark; excluded|
|PFBS|375-73-5|not identified in scope|none|4|4|2|7|5000|NA|benchmark; excluded|

## Added chemicals: empirical MDR flags (A–H) and ICE
|Chemical|A|B|C|D|E|F|G|H|ICE selected models|Predicted SMAVs|Predicted genera|Combined GMAVs|FAV mg/L|Factor|Benchmark mg/L|US002 printed pages|
|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
|PFNA|0|0|1|1|0|0|0|0|24|24|22|25|20.58|15.8|0.65|33–38|
|PFDA|1|0|1|1|0|0|0|0|46|46|38|42|15.71|15.8|0.50|39–47|
|8:2 FTUCA|1|0|0|1|0|0|0|0|53|52|43|45|1.171|15.8|0.037|63–73|
|7:3 FTCA|1|0|0|1|0|0|0|0|56|55|46|48|0.3727|15.8|0.012|74–84|

US002 Table 4-1 pp.11–12; Table 4-2 p.15 (PDF 31); Table Ex-1 p.xv (PDF 15); sections 5.4, 5.5, 5.8, 5.9; Tables 5-10, 5-13, 5-22, 5-25. PFOS and PFOA use US001/US003 as previously audited. Empirical coverage A–H: Salmonidae, second fish family, third chordate family, planktonic crustacean, benthic crustacean, insect, family outside Arthropoda/Chordata, additional insect order or phylum not already represented. Flags reflect EPA allocation, not counts of all available literature. Combined 8/8 does not convert benchmark to criterion. NA means not supplied in these documents, not no chronic data anywhere.

## Interpretations
Annex A decision group: 6 chemicals (PFOA, PFHxS, PFNA, PFDA, 8:2 FTUCA, 7:3 FTCA); empirical MDR 8,2,2,3,2,2. Five of six do not meet all eight empirical MDRs, four are 2/8. Within 2019 PFOA listing group alone: PFOA 8/8 vs both related compounds 2/8; stronger control-group comparison, same decision/year, distinct chemical identities. These are illustrative counts among selected EPA evaluation targets, not prevalence for all listed PFAS. PFNA/PFDA assessment predates 2025 decision; cannot claim post-listing gap for them. LC-PFCA decision SC-12/12 is Annex A; entry into force and party-specific application not assessed. No hazard rank or causal effect of listing inferred. EPA intentionally selected eight data-limited PFAS, so selection is nonrepresentative.

## Source provenance and audit
SC001 SHA-256 d972d4b0cbd8f9ab204cf216aac48af7a5b11e2a22d4bf23ea21f54882acd98a; US002 d423688aeadf57d271dc21c68d03e94313053fc57fdc97bab8dcf9f149a7f709; US001 ca66e88dd8432a7ad9acd4ebc450547d4257723a2a1f3e9d7f300cd3406dea95; US003 d4bfbfb196d46fc373f0dc0c11aa7a50725c5ed1f02ea2c289af0937c21705f1. All match previously registered hash values. SC001 Notes for Table 1 A1 says version 1 Nov 2026; Table 1 A1 and Tables 2/3 titles say version 2 Oct 2026. Preserve original; cite workbook with both labels and hash, do not assume table updated on Nov 1. SC001 marks PFNA/PFDA in Q:R, 8:2 FTUCA in H/L, 7:3 FTCA in H/N, PFOA in H/I, PFHxS in V/W (1-based Excel letters); indicative list is non-exhaustive. Official overview: https://www.pops.int/Implementation/IndustrialPOPs/PFAS/Overview/tabid/5221/Default.aspx (LC-PFCA decision SC-12/12).
New source SC002: user supplied PFHxS risk profile, UNEP/POPS/POPRC.14/6/Add.1, adopted September 2018, distributed 9 October 2018, 54 PDF pages, 1665132 bytes, SHA-256 2c5beb05285bf7d901a68b8aef2f45d05b40e37d3544cc63c2be1daa1cc04aac. pp.5–6 para.13 (read-across mainly for persistence), pp.23–24 paras.95–99 (limited aquatic evidence, analog inference, direct amphibian and bird evidence); pp.31–32 Table 5; p.33 para.138 conclusion. Official document landing page above; user file download origin unknown. Local received, raw not uploaded. No claim that POPRC used read-across as sole toxicity evidence. LC-PFCA risk profile UNEP/POPS/POPRC.18/11/Add.4 identified but not yet fully evaluated, and PFOA-related compound-specific evidence requires risk-profile review. Preserve manuscript v1 pending choice of expanded scope.
