# Meta App Review — Submission Pack
**App:** T1-Creator Discovery (App ID `1247882010640734`)
**Business:** Bachatt (Business Portfolio `1705848206635343`)
**Permissions requested:** `instagram_creator_marketplace_discovery` (+ `facebook_creator_marketplace_discovery`)
**Access level:** Advanced Access
**Integration type:** Server-to-server (backend, no end-user login)

---

## 0) Before you submit — App Settings to fill (Dashboard → Settings → Basic)
- **App name:** Bachatt Creator Discovery
- **Category:** Business and Pages
- **Privacy Policy URL:** `https://<your-host>/privacy-policy.html`
- **User Data Deletion:** → choose "Data Deletion Instructions URL" → `https://<your-host>/data-deletion.html`
- **Terms of Service URL:** `https://<your-host>/terms.html`
- **App Domains:** `<your-host>`  (e.g. `bachatt-creator-discovery.netlify.app`)
- **Business verification:** must show **Verified** (it inherits from the "Bachatt" business — confirm in Security Center)
- App must be in **Live** mode.

> Host the 4 HTML files in this folder anywhere (GitHub Pages, Netlify drop, Vercel). Then replace `<your-host>` above and in the screencast.

---

## 1) Permission use-case description
*(Paste into: "Tell us how your app uses instagram_creator_marketplace_discovery")*

Bachatt is a personal-savings and micro-investment app for Indian users. We run influencer **Partnership Ads** on Instagram across seven language markets (Hindi, Telugu, Tamil, Kannada, Marathi, Bengali, and English). Today our growth team selects creators manually inside the Instagram Creator Marketplace UI, which does not scale across languages and dozens of campaigns per week.

We use `instagram_creator_marketplace_discovery` on the **GET /{ig-user-id}/creator_marketplace_creators** endpoint to programmatically retrieve the list of creators Instagram has matched to our onboarded brand accounts, together with their public marketplace attributes (username, follower count, audience and content fit signals). Our internal back-office tool ingests this list nightly and ranks creators by language, audience-size band, and topical relevance to savings/finance content, so our media buyers can shortlist creators for Partnership Ads faster and more consistently.

The data is used **only internally** by Bachatt's growth team for creator selection. We do not display creator data to external/public users, we do not resell it, and we do not contact creators outside Instagram's Partnership Ads tools. We retrieve, rank, store the shortlist, and create Partnership Ads — nothing else.

We also request `facebook_creator_marketplace_discovery` to perform the equivalent discovery for our Facebook brand Pages in the same workflow.

---

## 2) Step-by-step reviewer instructions
*(Paste into: "Provide step-by-step instructions on how to test")*

This is a **server-to-server** integration; there is no consumer-facing login. To verify:

1. Our app uses a **System User / Page access token** owned by the "Bachatt" business (Business ID `1705848206635343`), which is onboarded to the Instagram Creator Marketplace as a brand on accounts such as @buchutt_global (IG user id `17841478684356296`).
2. The backend calls:
   `GET https://graph.facebook.com/v21.0/17841478684356296/creator_marketplace_creators?fields=id,username,name,follower_count,is_verified&limit=25`
   using a Page access token that holds the `instagram_creator_marketplace_discovery` scope.
3. The endpoint returns the list of marketplace-matched creators for that brand account. Our nightly job (see screencast) writes this list into our internal ranking sheet used by media buyers.
4. The attached screencast shows the live API request, the returned creator list, and how the ranked output appears in our internal tool.

Test token, app id, and a sample response are included in the screencast. We are happy to provide a scoped test token to the review team on request.

---

## 3) Screencast script (record 60–90s, 1080p, English)
*(Meta requires a video showing the permission in use. Screen-record this:)*

1. **(0–10s)** Show the App Dashboard for **T1-Creator Discovery** (App ID `1247882010640734`) → App Review → Permissions, with `instagram_creator_marketplace_discovery` visible. Voiceover: "This is the Bachatt Creator Discovery app requesting Instagram Creator Marketplace discovery."
2. **(10–35s)** Show a terminal running `python test_creator_discovery.py 17841478684356296`. Point out the line `has discovery scope: True` and the returned creator list (JSON). Voiceover: "Our backend calls creator_marketplace_creators with a Page token to fetch creators Instagram matched to our onboarded brand."
3. **(35–70s)** Switch to the internal ranking view (`index.html` demo, or your real sheet) showing creators ranked by language and follower band. Voiceover: "We rank these creators by language and audience size so our media buyers can shortlist them for Partnership Ads."
4. **(70–90s)** Show the Instagram Partnership Ads / Ads Manager where a shortlisted creator is used. Voiceover: "Selected creators are activated only through Instagram's Partnership Ads tools. Data is used internally and never shared publicly."

> Tip: blur/redact the actual access token in the terminal before recording.

---

## 4) Notes
- Standard Access returns **mock** creators (`mocked_username_1…`) — that is expected and is itself evidence the integration is wired correctly. Advanced Access (this submission) unlocks real data.
- Rate limit: 1,000 calls/user/hour. Our job runs once nightly per brand account — well within limits.
- If reviewers ask for the Facebook equivalent, the same flow applies to `facebook_creator_marketplace_discovery` on our Facebook Pages.
