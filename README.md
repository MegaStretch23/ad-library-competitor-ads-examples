# Find a competitor's longest-running Google ads

A short, standard-library Python script. It runs the Apify Actor
[`johnveds15/ad-library-competitor-ads`](https://apify.com/johnveds15/ad-library-competitor-ads)
(I built it), which reads Google's public Ads Transparency Center, then sorts the ads by how long they have been shown.

```bash
export APIFY_TOKEN=...          # your own token, from the Apify console
python3 longest_running.py hubspot.com US 40
```

Arguments: competitor (domain or company name), 2-letter region, maximum ads to read.

## Output from a run on 2026-12-23 (first three rows)

```
40 ads read for hubspot.com (US)
 1885 days  text   Hubspot, Inc.  https://adstransparency.google.com/advertiser/AR10072600183532683265/creative/CR07622365527788224513
 1885 days  text   Hubspot, Inc.  https://adstransparency.google.com/advertiser/AR10072600183532683265/creative/CR07555406918924107777
 1644 days  text   Hubspot, Inc.  https://adstransparency.google.com/advertiser/AR10072600183532683265/creative/CR16103280037200920577
```

## Two things to know before you read the numbers

- A domain search also returns other advertisers whose ads point at that domain. In a second run with the same input,
  32 of 40 rows were `Hubspot, Inc.`, one was `HubSpot`, and the other 7 were other companies, including agencies. Filter on `advertiserId` if you only want the brand's own ads.
- The Actor stops at the limit you pass, so `40` is a sample, not the whole account. Raise the limit for a fuller list.

The Actor charges per ad returned ($1 per 1,000 ads at the time of writing; check the Store page for the current price).
