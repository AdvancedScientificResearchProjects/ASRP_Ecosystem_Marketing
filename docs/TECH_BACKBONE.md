**English | [Русский](TECH_BACKBONE.ru.md)**

[ASRP ecosystem](../README.md) → [Technology and AI](sections/TECHNOLOGY_AND_AI.md) → **The backbone: asrp.tech**

# ASRP Ecosystem — The backbone: asrp.tech

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-tech-backbone-mobile.en.svg"><img src="assets/sections/header-tech-backbone.en.svg" width="100%" alt="Two halves of a connector illustrate how a product integrates with asrp.tech. Each product registers its items and prices and uses shared accounts and payments."></picture>

*Two halves of a connector illustrate how a product integrates with asrp.tech. Each product registers its items and prices and uses shared accounts and payments.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-tech-backbone-mobile.en.svg"><img src="assets/sections/facts-tech-backbone.en.svg" width="100%" alt="In short. ASRP ID: one login for five sites (running); 5 products: already work together (running); One checkout: through Stripe or PayPal (built); 80% to the author: 20% to the platform (built)"></picture>

**On this page:** [The one rule](#the-one-rule) · [One account: ASRP ID](#one-account-asrp-id) · [Accreditation: apply once, accepted everywhere](#accreditation-apply-once-accepted-everywhere) · [Ecosystem payment, step by step](#ecosystem-payment-step-by-step) · [How a new product connects](#how-a-new-product-connects) · [Banners, sales and coupons](#banners-sales-and-coupons) · [Support pages for authors](#support-pages-for-authors) · [Related materials](#related-materials) · [UTM: knowing where people come from](#utm-knowing-where-people-come-from) · [What is left to do](#what-is-left-to-do) · [Where next](#where-next)

<!-- section-nav:end -->

> Statuses and figures on this page are as of 29 December 2026. The only money figures here are the fixed 80/20 split and one published course price; that courses have been sold is owner-stated, not verified.

[asrp.tech](https://asrp.tech) is the shared service behind every connected ASRP product: it knows who a person is, which authors are accredited, what is for sale and what has been paid for. Because of it, the school, the media, the journal and the art marketplace do not each need their own accounts and payment system, and a new product can start selling without building them.

In the [money wheel](MONEY_WHEEL.md), asrp.tech holds two of the five steps: the one account and the ecosystem payment.

## The one rule

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-tech-backbone-mobile.en.svg"><img src="assets/sections/open-tech-backbone.en.svg" width="100%" alt="A large key and four houses: ASRP&#x27;s school, news site, journal and art marketplace. The key is an account on the fifth site, asrp.tech: a person registers once and uses it to enter each of them."></picture>

*A large key and four houses: ASRP's school, news site, journal and art marketplace. The key is an account on the fifth site, asrp.tech: a person registers once and uses it to enter each of them.*

asrp.tech answers "who is this person, and are they accredited?" The product decides what that person may do.

| Lives in asrp.tech | Lives in each product |
|---|---|
| People and sign-in | Roles: author, staff, expert, curator |
| Accreditation of authors | The content: courses, articles, artworks |
| Items for sale, orders, payments | Review and publication |
| Revenue, discounts, banners | Opening what the buyer has paid for |

Five products work together this way: asrp.tech itself, the [Arcanum12th school](SCHOOL.md), [ASRP.media](PRODUCT_MEDIA.md), the [ASRP.science journal](PRODUCT_JOURNAL.md) and [ASRP.art](PRODUCT_ART.md). They share one interface kit, so they look and behave alike. A sixth, the [Global Forecasting System (GFS)](PRODUCT_GFS.md), is not connected yet.

## One account: ASRP ID

A person registers once and receives an ASRP ID, which works in every connected product.

1. The reader chooses to sign in on a product's site.
2. asrp.tech confirms who they are and sends them back with a short-lived signed pass.
3. The product checks the signature. On the first visit it creates the reader's local profile automatically, with no second registration.

The school's Telegram bot belongs to the same ecosystem. Its referral codes count the people each user has invited.

## Accreditation: apply once, accepted everywhere

Readers need no accreditation; authors need it to publish. The author applies on the asrp.tech site and chooses a kind of work:

<sub>Product · Kinds of accreditation</sub>

<img align="left" width="64" src="assets/sections/in-cap-tech.svg" alt=""> **School**<br>course, consultation<br clear="left">

<img align="left" width="64" src="assets/sections/in-page-tech.svg" alt=""> **Journal**<br>scientific publication<br clear="left">

<img align="left" width="64" src="assets/sections/in-play-tech.svg" alt=""> **Media**<br>news, interview<br clear="left">

<img align="left" width="64" src="assets/sections/in-brush-tech.svg" alt=""> **ASRP.art**<br>author, expert<br clear="left">

Once an author is verified for one product, every other product accepts it: a verified course author does not apply again to write for the media. The art expert is a separate case and needs the number of a school diploma, and serial numbers on diplomas are planned.

## Ecosystem payment, step by step

Ecosystem payment is built, and courses have already been sold through it (owner-stated, not verified). A sale goes through five steps:

1. **The item is registered.** The product tells asrp.tech what is for sale and at what price.
2. **The buyer places an order** under their own ASRP ID.
3. **The buyer pays** through a payment provider, Stripe or PayPal.
4. **The provider confirms the payment.** asrp.tech verifies the confirmation, marks the order as paid and records the buyer's right of access.
5. **The product learns about it** and opens what was bought.

Each product learns about the payment in the way that suits it:

<sub>Product · How it learns</sub>

<img align="left" width="64" src="assets/sections/in-cap-tech.svg" alt=""> **School**<br>asrp.tech sends it a signed message<br clear="left">

<img align="left" width="64" src="assets/sections/in-play-tech.svg" alt=""> **Media**<br>It asks asrp.tech what the reader has access to<br clear="left">

<img align="left" width="64" src="assets/sections/in-page-tech.svg" alt=""> **Journal**<br>It asks about access and also receives signed messages<br clear="left">

<img align="left" width="64" src="assets/sections/in-brush-tech.svg" alt=""> **ASRP.art**<br>It checks the state of the order until it is paid<br clear="left">

### Who gets what

The author or seller receives 80% and the platform 20%. The commission is withheld from the author's payout, not added to the buyer's price. For example, a course with a published price of USD 3,000 costs the buyer USD 3,000, of which USD 2,400 is the author's share and USD 600 the platform's.

A revenue journal showing what each author has earned is built. Staff record the payouts, following the model first used in ASRP.art; automatic payouts are planned.

## How a new product connects

A new product registers its items and prices with asrp.tech and uses the same account and the same payment. The ASRP shop is planned to connect this way when it opens, so it will not need a payment system of its own. The school bot takes no payments: it sends the buyer to the website.

A course or an article can be opened the moment it is paid for. A physical item also has to be delivered: delivery is handled with DHL (owner-stated, not verified), while the delivery address, shipping, stock and returns inside ecosystem payment are in development. The items themselves are listed in [Goods and crowdfunding](GOODS_AND_CROWDFUNDING.md).

## Banners, sales and coupons

All promotions are managed in one place, asrp.tech:

<img align="left" width="64" src="assets/sections/in-flag-tech.svg" alt=""> **Banners**<br>appear on the school, journal and art sites. The media shows them in its own block on article pages.<br clear="left">

<img align="left" width="64" src="assets/sections/in-cart-tech-92.svg" alt=""> **Sales and coupons**<br>are discounts applied when the buyer pays. Coupons are built for the school and the media; in the journal they are built and not switched on yet; ASRP.art does not take them yet.<br clear="left">

This is how a reader of an article finds a course, and a student finds a product.

## Support pages for authors

An accredited author can turn on a support page and accept donations from readers. The page's statistics show which sources bring supporters, and a partner Telegram bot reports the same figures.

## Related materials

An author can attach links to public materials in other products: a journal article to an interview, a course to an artwork. Targets come from a fixed list of ASRP materials rather than arbitrary addresses, and the links appear on the page where the author placed them. For the reader it is a next step; for the ecosystem, a way to pass attention between products without advertising.

## UTM: knowing where people come from

UTM tags are short labels in a link that say where a visitor came from: which site, which kind of link, which campaign. The ecosystem has its own system for them.

<sub>What is captured · Where it reaches · Stage</sub>

<img align="left" width="64" src="assets/sections/in-globe-tech-92.svg" alt=""> **Tags in the link a visitor arrives by**<br>The visitor's browser, on the asrp.tech, media, school and shop sites and in the author panels<br>*Stage:* <img src="assets/sections/stage-0.en.svg" height="24" align="absmiddle" alt="running"><br clear="left">

<img align="left" width="64" src="assets/sections/in-person-tech.svg" alt=""> **First and last source, medium and campaign**<br>The person's record at registration<br>*Stage:* <img src="assets/sections/stage-0.en.svg" height="24" align="absmiddle" alt="running"><br clear="left">

<img align="left" width="64" src="assets/sections/in-heart-tech.svg" alt=""> **Tags and clicks on support pages**<br>Reports by source, medium and campaign<br>*Stage:* <img src="assets/sections/stage-0.en.svg" height="24" align="absmiddle" alt="running"><br clear="left">

<img align="left" width="64" src="assets/sections/in-cap-tech.svg" alt=""> **Behaviour on school pages, with first and last source**<br>Session records<br>*Stage:* <img src="assets/sections/stage-0.en.svg" height="24" align="absmiddle" alt="running">; reports <img src="assets/sections/stage-2.en.svg" height="24" align="absmiddle" alt="in development"><br clear="left">

<img align="left" width="64" src="assets/sections/in-chart-tech.svg" alt=""> **Course page statistics**<br>A data service for reports<br>*Stage:* <img src="assets/sections/stage-1.en.svg" height="24" align="absmiddle" alt="built"><br clear="left">

<img align="left" width="64" src="assets/sections/in-link-tech.svg" alt=""> **Tags on related-material cards of the school and the journal**<br>The link itself, added automatically<br>*Stage:* <img src="assets/sections/stage-1.en.svg" height="24" align="absmiddle" alt="built"><br clear="left">

<img align="left" width="64" src="assets/sections/in-flag-tech.svg" alt=""> **Tags on banner links**<br>The link itself, added automatically<br>*Stage:* <img src="assets/sections/stage-2.en.svg" height="24" align="absmiddle" alt="in development"><br clear="left">

<img align="left" width="64" src="assets/sections/in-cart-tech.svg" alt=""> **The buyer's source**<br>The order<br>*Stage:* <img src="assets/sections/stage-2.en.svg" height="24" align="absmiddle" alt="in development"><br clear="left">

The last two rows matter most for the money wheel. Once they are done, the ecosystem can calculate which sales came through a banner and what share is due to the media that showed it.

## What is left to do

<sub>Link · What exists · What is left</sub>

<img align="left" width="64" src="assets/sections/in-pencil-tech-92.svg" alt=""> **Accreditation of new authors**<br>Application, review, one status for all products<br>*What is left:* Finish the application process for new authors — in development<br clear="left">

<img align="left" width="64" src="assets/sections/in-flag-tech-92.svg" alt=""> **Share of sales through a banner**<br>Banners; the source is known at registration<br>*What is left:* Add tags to banner links and carry the source into the order — in development<br clear="left">

<img align="left" width="64" src="assets/sections/in-box-tech-116.svg" alt=""> **Physical goods**<br>Registering items, orders, payment; delivery with DHL (owner-stated, not verified)<br>*What is left:* Address, delivery, stock and returns inside ecosystem payment — in development<br clear="left">

<img align="left" width="64" src="assets/sections/in-coin-tech.svg" alt=""> **Payouts to authors**<br>The 80/20 split, the revenue journal, payouts recorded by staff<br>*What is left:* Automatic payouts — planned<br clear="left">

<img align="left" width="64" src="assets/sections/in-gfs-tech.svg" alt=""> **GFS**<br>Its own plans, subscriptions and API keys<br>*What is left:* Connect it to the one account and ecosystem payment<br clear="left">

The other parts of the wheel are described in [Money wheel](MONEY_WHEEL.md), and examples of its documented steps in [What already works together](CHAINS.md).

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

A shared account connects ASRP's sites. We run the work on them and on our other projects in our own command centre, AION: the next page is about it. **[AION and 915 agents →](AION_AND_AGENTS.md)**

<a href="AION_AND_AGENTS.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/go-aion-and-agents-mobile.en.svg"><img src="assets/sections/go-aion-and-agents.en.svg" width="100%" alt="AION and 915 agents"></picture></a>

**More behind this door**

<img src="assets/sections/here-tech-backbone.en.svg" width="148" alt="One account and payment (you are here)"> <a href="AION_AND_AGENTS.md"><img src="assets/sections/mini-aion-and-agents.en.svg" width="148" alt="AION and 915 agents"></a> <a href="CONTRACT_ENGINEERING.md"><img src="assets/sections/mini-contract-engineering.en.svg" width="148" alt="Engineering by contract"></a>

**One account and payment** · [AION and 915 agents](AION_AND_AGENTS.md) · [Engineering by contract](CONTRACT_ENGINEERING.md)

**Back to the door:** [Technology and AI](sections/TECHNOLOGY_AND_AI.md)

<a href="sections/TECHNOLOGY_AND_AI.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-tech-mobile.en.svg"><img src="assets/sections/gate-tech.en.svg" width="100%" alt="Technology and AI"></picture></a>

**All ten doors:** [About ASRP](sections/COMPANY.md) · [Research and patents](sections/RESEARCH.md) · [Media](sections/MEDIA_AND_JOURNAL.md) · [School](sections/SCHOOL.md) · [Consciousness economy](sections/GMS_AND_GFS.md) · [Art, devices, objects](sections/ART_AND_GOODS.md) · [How ASRP earns](sections/HOW_ASRP_EARNS.md) · [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--the-backbone-asrptech) · [EN](TECH_BACKBONE.md) · [RU](TECH_BACKBONE.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
