**English | [Русский](TECH_BACKBONE.ru.md)**

[ASRP ecosystem](../README.md) → [Technology and AI](sections/TECHNOLOGY_AND_AI.md) → **The backbone: asrp.tech**

<!-- section-nav:start -->
In this section: **One account and payment** · [AION and 915 agents](AION_AND_AGENTS.md) · [Engineering by contract](CONTRACT_ENGINEERING.md)

<!-- section-nav:end -->

<div align="center">

# ASRP Ecosystem — The backbone: asrp.tech

</div>

> Statuses and figures on this page are as of 29 December 2026. The only money figures here are the fixed 80/20 split and one published course price; that courses have been sold is owner-stated, not verified.

---

[asrp.tech](https://asrp.tech) is the shared service behind every connected ASRP product: it knows who a person is, which authors are accredited, what is for sale and what has been paid for. Because of it, the school, the media, the journal and the art marketplace do not each need their own accounts and payment system, and a new product can start selling without building them.

In the [money wheel](MONEY_WHEEL.md), asrp.tech holds two of the five steps: the one account and the ecosystem payment.

## The one rule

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

| Product | Kinds of accreditation |
|---|---|
| School | course, consultation |
| Journal | scientific publication |
| Media | news, interview |
| ASRP.art | author, expert |

Once an author is verified for one product, every other product accepts it: a verified course author does not apply again to write for the media. The art expert is a separate case and needs the number of a school diploma, and serial numbers on diplomas are planned.

Before an application can be submitted, the applicant confirms their e-mail address.

## Ecosystem payment, step by step

Ecosystem payment is built, and courses have already been sold through it (owner-stated, not verified). A sale goes through five steps:

1. **The item is registered.** The product tells asrp.tech what is for sale and at what price.
2. **The buyer places an order** under their own ASRP ID.
3. **The buyer pays** through a payment provider, Stripe or PayPal.
4. **The provider confirms the payment.** asrp.tech verifies the confirmation, marks the order as paid and records the buyer's right of access.
5. **The product learns about it** and opens what was bought.

Each product learns about the payment in the way that suits it:

| Product | How it learns |
|---|---|
| School | asrp.tech sends it a signed message |
| Media | It asks asrp.tech what the reader has access to |
| Journal | It asks about access and also receives signed messages |
| ASRP.art | It checks the state of the order until it is paid |

### Who gets what

The author or seller receives 80% and the platform 20%. The commission is withheld from the author's payout, not added to the buyer's price. For example, a course with a published price of USD 3,000 costs the buyer USD 3,000, of which USD 2,400 is the author's share and USD 600 the platform's.

A revenue journal showing what each author has earned is built. Staff record the payouts, following the model first used in ASRP.art; automatic payouts are planned.

## How a new product connects

A new product registers its items and prices with asrp.tech and uses the same account and the same payment. The ASRP shop is planned to connect this way when it opens, so it will not need a payment system of its own. The school bot takes no payments: it sends the buyer to the website.

A course or an article can be opened the moment it is paid for. A physical item also has to be delivered: delivery is handled with DHL (owner-stated, not verified), while the delivery address, shipping, stock and returns inside ecosystem payment are in development. The items themselves are listed in [Goods and crowdfunding](GOODS_AND_CROWDFUNDING.md).

## Banners, sales and coupons

All promotions are managed in one place, asrp.tech:

- **Banners** appear on the school, journal and art sites. The media shows them in its own block on article pages.
- **Sales and coupons** are discounts applied when the buyer pays. Coupons are built for the school and the media; in the journal they are built and open by the owner's decision; ASRP.art does not take them yet.

This is how a reader of an article finds a course, and a student finds a product.

## Support pages for authors

An accredited author can turn on a support page and accept donations from readers. The page's statistics show which sources bring supporters, and a partner Telegram bot reports the same figures.

## Related materials

An author can attach links to public materials in other products: a journal article to an interview, a course to an artwork. Targets come from a fixed list of ASRP materials rather than arbitrary addresses, and the links appear on the page where the author placed them. For the reader it is a next step; for the ecosystem, a way to pass attention between products without advertising.

## UTM: knowing where people come from

UTM tags are short labels in a link that say where a visitor came from: which site, which kind of link, which campaign. The ecosystem has its own system for them.

| What is captured | Where it reaches | Stage |
|---|---|---|
| Tags in the link a visitor arrives by | The visitor's browser, on the asrp.tech, media, school and shop sites and in the author panels | running |
| First and last source, medium and campaign | The person's record at registration | running |
| Tags and clicks on support pages | Reports by source, medium and campaign | running |
| Behaviour on school pages, with first and last source | Session records | running; reports in development |
| Course page statistics | A data service for reports | built |
| Tags on related-material cards of the school and the journal | The link itself, added automatically | built |
| Tags on banner links | The link itself, added automatically | in development |
| The buyer's source | The order | in development |

The last two rows matter most for the money wheel. Once they are done, the ecosystem can calculate which sales came through a banner and what share is due to the media that showed it.

## What is left to do

| Link | What exists | What is left |
|---|---|---|
| Accreditation of new authors | Application, review, one status for all products | Finish the application process for new authors — in development |
| Share of sales through a banner | Banners; the source is known at registration | Add tags to banner links and carry the source into the order — in development |
| Physical goods | Registering items, orders, payment; delivery with DHL (owner-stated, not verified) | Address, delivery, stock and returns inside ecosystem payment — in development |
| Payouts to authors | The 80/20 split, the revenue journal, payouts recorded by staff | Automatic payouts — planned |
| GFS | Its own plans, subscriptions and API keys | Connect it to the one account and ecosystem payment |

The other parts of the wheel are described in [Money wheel](MONEY_WHEEL.md), and examples of its documented steps in [What already works together](CHAINS.md).

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [AION and the agents hierarchy →](AION_AND_AGENTS.md)

[↑ Main page](../README.md) · [ASRP in five minutes](ASRP_IN_FIVE_MINUTES.md) · [All pages](README.md)

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--the-backbone-asrptech) · [EN](TECH_BACKBONE.md) · [RU](TECH_BACKBONE.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
