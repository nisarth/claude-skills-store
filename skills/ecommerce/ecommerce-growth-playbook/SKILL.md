---
name: ecommerce-growth-playbook
description: >-
  Launch and grow an online store (Shopify, WooCommerce, Etsy, eBay, Amazon, TikTok Shop)
  by chaining the ecommerce, SEO, marketing, image and video skills in this store: setup,
  catalog, product pages, pricing and margins, traffic, email, conversion and retention.
  Use when the user says "start an online store", "grow my Shopify store", "sell on Etsy",
  "ecommerce strategy", "more sales", or "improve my product pages".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [ecommerce, shopify, woocommerce, etsy, amazon, growth]
---

# Ecommerce Growth Playbook

A staged plan from first product to repeat customers. Each stage names the skills to load.

## Step 0: Platform and model
| Situation | Platform | Start with |
|---|---|---|
| Own brand, fast setup | Shopify | `shopify-store-setup`, `shopify` |
| Content-heavy, WordPress already | WooCommerce | `wp-woocommerce-dev`, `woocommerce-health-check` |
| Handmade, digital or print on demand | Etsy | `etsy-shop-setup`, `etsy-seller-guide` |
| Marketplace reach | Amazon, eBay, Walmart, TikTok Shop | `multichannel-ecommerce`, `ebay-seller-guide` |
| Custom checkout or SaaS billing | Stripe | `stripe-best-practices`, `stripe-integration` |

Also decide the model: own inventory, dropshipping (`dropshipping-product-research`, `shopify-dropshipping`), print on demand (`etsy-print-on-demand`), subscriptions (`ecommerce-subscription-model`).

## Stage 1: Validate (before spending)
- Demand and gaps: `market-gap-analysis`, `ecommerce-competitor-analysis`, `deep-web-research`
- Unit economics per product: `profit-margin-calculator-shopify` (or the Amazon, TikTok, Walmart variants). Do not launch a product under your target margin after fees, shipping, returns and ad cost.
- Output: `store/VALIDATION.md` with the go/no-go per product

## Stage 2: Brand and store build
- Brand: `ecommerce-branding` or `brand-identity-kit`, logo with `logo-design`
- Theme and speed: `shopify-theme-optimization`, `shopify-speed-optimization`
- Product photos and creative: `shopify-product-photography-guide`, `image-asset-pipeline`
- Policies, shipping and tax: `ecommerce-shipping-rates`, `shopify-tax-compliance` (confirm legal points with a professional)

## Stage 3: Product pages that convert
- Titles and copy: `product-title-optimization`, `product-description-generator`, `copywriting`
- On-page SEO and schema: `product-page-seo`, `shopify-seo`, `seo-schema`
- Trust: reviews (`review-monitoring`), clear returns, real delivery times
- Checkout: `ecommerce-checkout-optimization`, `shopify-cart-abandonment`

## Stage 4: Traffic
| Channel | Skills |
|---|---|
| Organic search | `ecommerce-keyword-research`, `shopify-blog-strategy`, `google-shopping-optimization` |
| Marketplace search | `etsy-seo`, `ebay-seo` |
| Paid | `ecommerce-ppc-strategy-planner`, `google-ads`, `facebook-ads`, `tiktok-ads`, `wasted-spend-finder` |
| Social and creators | `ecommerce-social-media-marketing`, `influencer-outreach`, `shoppable-video` |
| AI shopping assistants | `woo-agent-storefront`, `woo-catalog-perfection`, `ecommerce-feed-management` |

## Stage 5: Retention and AOV
- Email and SMS flows: `shopify-email-flows`, `ecommerce-email-marketing-builder`, `klaviyo-analyst`
- Upsell and bundles: `shopify-upsell-cross-sell`; loyalty: `shopify-loyalty-program`
- Churn and returns: `ecommerce-customer-retention`, `ecommerce-returns-management`

## Stage 6: Measure weekly
Track sessions, conversion rate, AOV, CAC, contribution margin, repeat rate. Use `shopify-analytics-guide`, `google-analytics`, `utm-attribution-strategy`. Keep `store/METRICS.md` with a weekly row and the one change you will test next (`ecommerce-ab-testing`).

## Rules
- No fake reviews, fake scarcity or misleading claims
- Never change live prices, publish products, launch ads or send campaigns without the user's explicit yes
- API keys for store, ad or payment platforms go in environment variables, never in files

## Related Skills
`website-build-playbook`, `digital-marketing-playbook`, `image-asset-pipeline`, `video-production-pipeline`, `skills-router`
