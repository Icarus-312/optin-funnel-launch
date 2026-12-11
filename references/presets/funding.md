# Preset: Business Funding

Confirm every value with the client. Copy lines: `funding-copy.md`.

## Meta
- Special ad category: Credit (Ads Manager labels it Financial products and services).
- Age, gender and some targeting are locked by the category.
- Never put a score number in a headline. Say "good credit".

## Survey
Qualifying question last, since asking credit early hurts completion.

```js
[
 {key:'fundingAmount', label:'How much funding are you looking to get?', options:['[ranges from client ceiling]']},
 {key:'timeline', label:'How soon do you need the capital?', options:['ASAP','30 - 60 days','3 - 6 months','Just exploring']},
 {key:'revenue', label:'On average, how much does your business bring in each month?', options:['[client ranges]']},
 {key:'creditScore', label:"Where's your credit score currently sitting?", options:['680+','640 - 679','600 - 639','Below 600','Not sure']}
]
```

- `QUALIFY_KEY`: `creditScore`
- `QUALIFY_VALUES_JS`: `['680+']`. Not sure stays out: it fires PageView only, routes unqualified, gets called anyway, and is tagged so its fundable rate can be measured. Add it only after 15 to 20 called leads fund at a similar rate. Revenue never gates the pixel.
- `ANSWER_PAYLOAD`: `fundingAmount:q.fundingAmount, creditScore:q.creditScore, timeline:q.timeline, revenue:q.revenue,`

## Copy limits
- "0%" must read as intro APR, with the client's confirmed period.
- Timeframes must be representative. No "in 30 days" promises.
- Confirm whether a credit pull happens before saying "no credit pull".
- No income claims. Testimonials stay on funding outcomes and carry a results-vary line.
- Skip lender counts and ratings unless real.

## Disclaimer
Results are not typical and individual outcomes will vary. Funding amounts depend on your credit profile, income, and lender criteria. Nothing on this page is a guarantee of funding, approval, or income. This site is not affiliated with or endorsed by any third-party platform.

## Defaults
- `WAIT_TEXT`: Analyzing your profile...
- `CTA`: See What I Qualify For
- `PAGE_TITLE`: See What You Qualify For
- `UNQUALIFIED_NEXT`: Funding requirements shift as credit profiles change. The best thing you can do right now is keep building your profile.
- `CALL_OUTCOME`: map out exactly what you qualify for
