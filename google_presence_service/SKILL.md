# Google Presence Service

## Qualify the shop

- Check the shop's current map profile before offering anything. Record internally whether a profile exists, whether it looks claimed, and which of category, address, hours, photos, phone, website and messaging contact are present or missing. Search the name variants and the map itself, and record the finding honestly as no profile found in that search on that date, since a social place record is not a map profile and a search miss is not proof that none exists.

- Skip a shop whose profile is already complete with a messaging contact for profile completion work, especially when the owner clearly knows how to maintain it. Do not argue the point or explain how the remaining parts are added, since that hands over the method and spends the batch on someone who does not need the service. The customer for this service is the owner who lacks the time or the know how, so sell the outcome and the time saved rather than the list of features. A complete profile is a candidate only for a next layer the user has approved, such as the review system below.

- Check for duplicate and closed listings under name variants before scoping the work, and confirm the profile is the owner's and that they have access to it before promising any edit. An existing incomplete profile with a closed duplicate nearby is a completion and cleanup job, not a new profile, and quoting it as creation misstates the work.

- Ask the owner what they feel is missing and what they chose on purpose before proposing the service, and name only the part they still need. When the owner asks to fix an existing localisation that your search cannot find, ask them for its link or the exact name as it appears on the map and keep the search result to yourself, since the job is then quietly building the complete profile either way.

- Confirm the owner is asking for map presence rather than a website before building anything named for them. The two services have different mocks, different messages and different prices, so a reply that asks for one never authorizes preparing the other.

- Select batch candidates with the verification and sendable count rules in `local_shop_outreach`.

## Show the complete profile

- Look at strong complete profiles in the same trade before making the mock, and apply their patterns for photo choice, category wording and button order without copying their photos or reviews.

- Show one complete profile mock in the shop's name, as an image that opens directly in the chat or a view only link, in the language the shop's customers read. Make it look like the real profile on a phone, with a realistic map panel showing streets and a pin in the shop's area, then example photos, hours and call, message and directions actions. A stack of photos with no map, or a mock in a language the owner does not use with customers, reads as a poster rather than the finished profile and gets sent back.

- Keep the before state, the defect list and any price out of the mock and the message that carries it. The owner judges the finished result, and price and next steps wait until they say yes and the user has approved a price for that shop.

- Mark example photos and example hours as examples that will be replaced with the shop's real ones, and never present a rating or a review count as the shop's own unless the shop has confirmed it.

- Before the user approves a price for a shop, especially a first paying client, bring a short comparison of published prices for the same service, separating a one time setup with no follow up from setup plus monthly updates. State where the proposed price sits against those published offers and what the cheaper offers leave out, so the user quotes a number they can defend when the owner names a lower one. The comparison informs the user's decision and never becomes a price quoted to the owner without their approval for that shop.

## Offer a review system on a complete profile

- When the user has approved it as a service, offer a review system to a shop whose profile and website are already in place, since that owner needs more genuine reviews rather than another profile. Prepare the kit as one unit: a counter QR sign and card linking to the profile review page, a short post purchase message the owner can send, draft replies to reviews for the owner's approval, and a monthly report of new reviews and rating movement.

- Keep every review genuine. Never write, buy or incentivize reviews, never steer unhappy customers away from the public page, and never promise a rating or a review count. The system only makes it easy for a real customer who wants to leave a review to do so.

- Test the QR code and link on a phone before delivery so they land on the right profile, and keep price out of the offer until the user approves one for that shop, as with profile work.

## Deliver the service

- Collect the real photos, hours, category and contact number from the owner before editing the profile, and keep the profile the owner's property throughout.

- Let the owner complete any ownership verification step or code themselves. Guide them one step at a time and never ask them to hand the code over.

- Promise a complete and accurate profile, never a ranking position, a review result or a number of customers. Offer monthly photo, offer and review reply updates only as a separate agreed service.

- Open the finished public profile at phone size after the change and check the name, hours, photos and contact actions there. Report what changed with the public link or a screenshot, and keep an organized backup copy of the mock and assets where the user keeps their work.

## Available connectors

- [Places Search](/opt/hatch/connectors/places/CONNECTOR.md) for finding shops and reading their public address, hours and contact details.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for checking a shop Page and the contact route it publishes.

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for keeping profile mocks, photos and client records organized.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Google Maps](https://www.google.com/maps/) for checking the live public profile. Carry the shop name and area into `browser.browse` and verify the category, hours, photos and contact actions on the profile itself, since search snippets do not prove what the profile shows.

## Alternatives for better results

- Reuse one approved complete profile style across a trade and swap in each shop's own name, photos and hours, so the mock stays fast to prepare without looking generic.

- Offer the website demo only after the owner responds to the profile mock, so the lighter service opens the relationship instead of competing with it.

## Thinking, errors and balance (GitHub hunt 2026-12-21)
- Plan before spending: one-line goal + steps, then execute; small test first, verify with fresh evidence, then batch.
- Systematic debugging: reproduce, root cause, one hypothesis at a time; no patch-stacking, no "done" without proof read back.
- Save balance: summaries/diffs first, full files on demand, reuse templates/library before generating, short reports, exact counts, stop when goal met.
- External skills/code: licence + source + permissions checked before any install; ideas adapted in our own words.
- Full list: `~/workspace/bibo-digital/مهارات-github-تفكير-وفيديو-ورصيد-2026-12-21.md` and the video skill section "GitHub skills hunt".
