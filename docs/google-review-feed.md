# Google review display

Katie Berry's owner-selected review appears immediately after Meet Nigel, with
the exact quote, author, five-star rating, publication date and full text in a
native HTML disclosure. No new review structured data is added.

Set `GOOGLE_REVIEW_SOURCE=business_profile` to display five reviews sorted by
publication date descending. The checked snapshot now contains all fourteen public
reviews retrieved from the connected Nigel Harvey Plumbing location through
Windsor.ai on 9 December 2026, including the December reviews by Darren
McBride, Mafalda Mendonca and Tim Chambers. All ratings are retained; no rating filter is
applied. The displayed last-checked date makes the snapshot's freshness clear.

Automatic updates additionally need `WINDSOR_REVIEWS_API_KEY` and
`WINDSOR_REVIEWS_ACCOUNT_ID=locations/7707747745090932311` on the existing Render
service. Store the API key only as a server environment variable. It must never
appear in GitHub, HTML or application logs. Obtaining the key requires the owner
to sign in to Windsor; the ChatGPT connector cannot disclose server credentials.
**Deployment checklist for automatic sync:** sign in to Windsor.ai using the
same account as the connected Nigel Harvey Plumbing Business Profile; open
Settings > API Access and retrieve your own secret API key. In the Render
Dashboard for the existing `nigel-harvey-quotes` web service, add
`WINDSOR_REVIEWS_API_KEY` to Environment, and verify that the existing
`GOOGLE_REVIEW_SOURCE` value is `business_profile` and
`WINDSOR_REVIEWS_ACCOUNT_ID` value is `locations/7707747745090932311`.
The environment-variable **names** were present on the service; their values
were not readable through the connected management tool. Save/redeploy
according to Render's service controls, then check that production displays a
current 'Last checked' date **after** the deployment. Use server logs to verify
the successful fetch without printing credentials. Do not paste or commit the
API key into chat, source code, client-side JavaScript or logs.

Do not describe automatic refresh as active until this has been completed and a
successful server-side fetch has been checked.

When configured, the website reads the documented Windsor Connectors API over
HTTPS on demand, at most once every six hours per running process. It requests
the full review list from 2000 through the current UTC date, orders by original
publication date, and displays five. Provider caching and plan limits also
affect when new reviews appear. No paid refresh option is used.

If the provider fails, times out, returns a pending job, an incomplete page or
invalid data, the most recent successful in-memory data is retained; otherwise
the checked snapshot is used. Failures retry after fifteen minutes. On process
restart the snapshot is available immediately. The last-checked date is shown
in every mode. The existing Places implementation remains available by clearing
`GOOGLE_REVIEW_SOURCE`; no database, customer documents or enquiry routes change.
