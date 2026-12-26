# Writing

Skills for professional and creative writing including blog posts, technical documentation, editing, newsletters, and academic papers.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [blog-post](blog-post/) | Draft engaging blog posts with SEO-friendly structure, headlines, and calls to action | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [technical-writing](technical-writing/) | Write clear technical documentation including guides, API docs, and architecture overviews | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [creative-writing](creative-writing/) | Craft creative content including stories, scripts, and narrative-driven marketing pieces | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [editing](editing/) | Edit and proofread content for clarity, grammar, tone, and structural coherence | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [newsletter](newsletter/) | Write newsletter editions with engaging subject lines, sections, and reader-friendly formatting | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [academic-paper](academic-paper/) | Structure and draft academic papers with proper citations, methodology, and findings sections | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [resume-cover-letter](resume-cover-letter/) | Write tailored resumes and cover letters highlighting relevant experience and achievements | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all writing skills:
```bash
./scripts/install.sh --category writing
```

Or install individual skills:
```bash
cp skills/writing/blog-post/SKILL.md ~/.claude/commands/blog-post.md
```

<!-- skills-index:start -->
## Full Skill Index (54)

| Skill | What it does | Source |
|---|---|---|
| [academic-paper](academic-paper/SKILL.md) | Structure and draft academic papers with proper sections, citations, and scholarly conventions. Trigger with "write an academic paper", "draft a research pap... | store original |
| [blog](blog/SKILL.md) | Full-lifecycle blog engine with 30 sub-skills, 12 content templates, 5-category 100-point scoring, and 5 specialized agents. Routes user requests to the righ... | infrasity-labs/dev-gtm-claude-skills |
| [blog-analyze](blog-analyze/SKILL.md) | Audit and score blog posts on a 5-category 100-point scoring system covering content quality, SEO optimization, E-E-A-T signals, technical elements, and AI c... | infrasity-labs/dev-gtm-claude-skills |
| [blog-audio](blog-audio/SKILL.md) | Generate audio narration of blog posts using Google Gemini TTS. Supports summary narration, full article read-aloud, and two-speaker podcast/dialogue mode wi... | infrasity-labs/dev-gtm-claude-skills |
| [blog-audit](blog-audit/SKILL.md) | Full-site blog health assessment scanning all blog files for quality scores, orphan pages, topic cannibalization, stale content, and AI citation readiness. S... | infrasity-labs/dev-gtm-claude-skills |
| [blog-brand](blog-brand/SKILL.md) | Establish durable brand and voice context for cross-skill consumption. Generates BRAND.md (audience, positioning, do/don't editorial rules, taboo phrases, co... | infrasity-labs/dev-gtm-claude-skills |
| [blog-brief](blog-brief/SKILL.md) | Generate detailed content briefs for blog posts with target keywords, content outlines, competitive analysis, recommended statistics, image and chart suggest... | infrasity-labs/dev-gtm-claude-skills |
| [blog-calendar](blog-calendar/SKILL.md) | Generate editorial calendars for blogs with topic clusters, publishing schedules, content decay detection, freshness update plans, seasonal opportunities, co... | infrasity-labs/dev-gtm-claude-skills |
| [blog-cannibalization](blog-cannibalization/SKILL.md) | Detect keyword cannibalization across blog posts by extracting primary keywords from titles and headings, clustering semantically similar targets, and flaggi... | infrasity-labs/dev-gtm-claude-skills |
| [blog-chart](blog-chart/SKILL.md) | Generate dark-mode-compatible inline SVG data visualization charts for blog posts. Supports horizontal bar, grouped bar, donut, line, lollipop, area, and rad... | infrasity-labs/dev-gtm-claude-skills |
| [blog-cluster](blog-cluster/SKILL.md) | Semantic topic cluster planning and automated execution engine for claude-blog. Performs SERP-based keyword research, groups keywords by search intent and SE... | infrasity-labs/dev-gtm-claude-skills |
| [blog-discourse](blog-discourse/SKILL.md) | Research what people are actually saying about a topic in the last 30 days across Reddit, X / Twitter, YouTube, Hacker News, dev.to, Medium, and other public... | infrasity-labs/dev-gtm-claude-skills |
| [blog-factcheck](blog-factcheck/SKILL.md) | Verify statistics and claims in blog posts by fetching cited source URLs and checking if the claimed data actually appears on the page. Extracts all statisti... | infrasity-labs/dev-gtm-claude-skills |
| [blog-flow](blog-flow/SKILL.md) | FLOW framework integration for bloggers. Evidence-led content workflow using the Find, Optimize, Win loop with stage-specific AI prompts from the FLOW knowle... | infrasity-labs/dev-gtm-claude-skills |
| [blog-geo](blog-geo/SKILL.md) | AI citation readiness audit ONLY (does not touch Google rankings, use blog-rewrite for combined Google+AI work). Use whenever the user wants their content to... | infrasity-labs/dev-gtm-claude-skills |
| [blog-google](blog-google/SKILL.md) | Google API integration for blog performance: PageSpeed Insights, CrUX Core Web Vitals with 25-week history, Search Console performance, URL Inspection, Index... | infrasity-labs/dev-gtm-claude-skills |
| [blog-image](blog-image/SKILL.md) | AI image generation and editing for blog content powered by Gemini via MCP. Claude acts as Creative Director - interpreting intent, selecting domain expertis... | infrasity-labs/dev-gtm-claude-skills |
| [blog-locale-audit](blog-locale-audit/SKILL.md) | Audit a directory of multilingual blog content for completeness, consistency, hreflang correctness, meta-tag parity, and freshness. Builds a translation cove... | infrasity-labs/dev-gtm-claude-skills |
| [blog-localize](blog-localize/SKILL.md) | Cultural adaptation for translated content. Run AFTER blog-translate completes. Adjusts brand examples, CTAs, legal references, and formality for the target ... | infrasity-labs/dev-gtm-claude-skills |
| [blog-multilingual](blog-multilingual/SKILL.md) | One-command multilingual blog creation. Writes a blog post, translates it into user-specified languages, applies cultural adaptation, and emits hreflang tags... | infrasity-labs/dev-gtm-claude-skills |
| [blog-notebooklm](blog-notebooklm/SKILL.md) | Query Google NotebookLM notebooks for source-grounded, citation-backed answers from user-uploaded documents. Manages notebook library, handles Google authent... | infrasity-labs/dev-gtm-claude-skills |
| [blog-outline](blog-outline/SKILL.md) | SERP-informed outline generation with H2/H3 heading hierarchy, competitive content gap analysis, section-by-section word count targets, chart and image place... | infrasity-labs/dev-gtm-claude-skills |
| [blog-persona](blog-persona/SKILL.md) | Create and manage writing personas with NNGroup 4-dimension tone framework (Funny-Serious, Formal-Casual, Respectful-Irreverent, Enthusiastic-Matter-of-fact)... | infrasity-labs/dev-gtm-claude-skills |
| [blog-post](blog-post/SKILL.md) | Write blog posts from ideation to publish-ready draft. Trigger with "write a blog post about", "draft a post on", "create an article about", "blog about", or... | store original |
| [blog-post-counter](blog-post-counter/SKILL.md) | Counts and compares blog posts across a target and competitors, audits content freshness via sitemap lastmod dates, and maps competitor organic keywords (US,... | infrasity-labs/dev-gtm-claude-skills |
| [blog-repurpose](blog-repurpose/SKILL.md) | Repurpose blog posts for social media, email, YouTube, Reddit, and LinkedIn. Generates Twitter/X threads, LinkedIn articles, YouTube scripts, Reddit discussi... | infrasity-labs/dev-gtm-claude-skills |
| [blog-rewrite](blog-rewrite/SKILL.md) | Rewrite and optimize existing blog posts for Google rankings (December 2025 Core Update, E-E-A-T) and AI citations (GEO/AEO). Full rewrite for both Google ra... | infrasity-labs/dev-gtm-claude-skills |
| [blog-schema](blog-schema/SKILL.md) | Generate complete JSON-LD schema markup for blog posts including BlogPosting, Person, Organization, BreadcrumbList, FAQPage, and ImageObject. Validates again... | infrasity-labs/dev-gtm-claude-skills |
| [blog-seo-check](blog-seo-check/SKILL.md) | Post-writing SEO validation with pass/fail checklist covering title tag length and keyword placement, meta description quality, heading hierarchy and keyword... | infrasity-labs/dev-gtm-claude-skills |
| [blog-strategy](blog-strategy/SKILL.md) | Blog strategy development including topic cluster architecture with hub-and-spoke design, audience mapping, competitive landscape analysis, AI citation surfa... | infrasity-labs/dev-gtm-claude-skills |
| [blog-taxonomy](blog-taxonomy/SKILL.md) | Extract, suggest, and sync tags and categories for blog posts across all major CMS platforms. Supports WordPress REST API, Shopify GraphQL, Ghost Content API... | infrasity-labs/dev-gtm-claude-skills |
| [blog-translate](blog-translate/SKILL.md) | Translate existing blog posts into one or more target languages with SEO-optimized localization. Produces native-quality translations that preserve markdown ... | infrasity-labs/dev-gtm-claude-skills |
| [blog-write](blog-write/SKILL.md) | Write new blog articles from scratch optimized for Google rankings and AI citations. Generates full articles with template selection, answer-first formatting... | infrasity-labs/dev-gtm-claude-skills |
| [blog-writing-guide](blog-writing-guide/SKILL.md) | Write, review, and improve blog posts for the Sentry engineering blog following Sentry's specific writing standards, voice, and quality bar. Use this skill w... | getsentry/skills |
| [claims-register](claims-register/SKILL.md) | Keep a register of every factual claim in published content: evidence, status, confidence, date checked, re-check date, and what to do when a source changes.... | store original |
| [crafting-effective-readmes](crafting-effective-readmes/SKILL.md) | Use when writing or improving README files. Not all READMEs are the same - provides templates and guidance matched to your audience and project type. | softaworks/agent-toolkit |
| [creative-writing](creative-writing/SKILL.md) | Creative writing assistance for stories, scripts, dialogue, world-building, character development, and narrative structure. Trigger with "write a story", "he... | store original |
| [editing](editing/SKILL.md) | Edit and proofread text for grammar, clarity, structure, tone, and readability. Trigger with "edit this", "proofread", "review my writing", "improve this dra... | store original |
| [fact-check-workflow](fact-check-workflow/SKILL.md) | Structured fact-checking workflow. Use when verifying claims for publication, rating claims, or setting pre-publication checks. | jamditis/claude-skills-journalism |
| [humanizer](humanizer/SKILL.md) | Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose for AI tells: not-X-but-Y contrasts, ... | blader/humanizer |
| [indian-language-content](indian-language-content/SKILL.md) | Write, adapt and check marketing and website content in Hindi, Gujarati, Hinglish and other Indian languages so it reads like a local person wrote it, and ma... | store original |
| [meanest-editor](meanest-editor/SKILL.md) | Roast a pitch or press release with the eye of a veteran PR director. Honest, sharp, constructive - never cruel for its own sake. | elvisun/newsjack |
| [newsletter](newsletter/SKILL.md) | Write email newsletters with curated content, summaries, formatted sections, compelling subject lines, and preview text. Trigger with "write a newsletter", "... | store original |
| [ogilvy-copywriting](ogilvy-copywriting/SKILL.md) | Apply David Ogilvy's advertising principles when writing or reviewing copy, headlines, product descriptions, landing pages, ads, emails, or any persuasive te... | infrasity-labs/dev-gtm-claude-skills |
| [professional-communication](professional-communication/SKILL.md) | Guide technical communication for software developers. Covers email structure, team messaging etiquette, meeting agendas, and adapting messages for technical... | softaworks/agent-toolkit |
| [reddit-comments](reddit-comments/SKILL.md) | Draft, review, and refactor Reddit comments for any company by providing a domain URL and a Reddit thread. Dynamically extracts product knowledge, approved t... | infrasity-labs/dev-gtm-claude-skills |
| [resume-cover-letter](resume-cover-letter/SKILL.md) | Write and optimize resumes and cover letters tailored to specific job descriptions. Trigger with "write a resume", "update my CV", "cover letter for", "tailo... | store original |
| [social-media-posts](social-media-posts/SKILL.md) | Create platform-specific social media posts for LinkedIn, Facebook, Instagram, and Reddit. Handles character limits, hashtag strategies, hook placement, and ... | infrasity-labs/dev-gtm-claude-skills |
| [source-verification](source-verification/SKILL.md) | Verify sources, claims, images, video, documents, interviews, and synthetic media with SIFT and a durable evidence trail. Use before relying on uncertain mat... | jamditis/claude-skills-journalism |
| [stop-slop](stop-slop/SKILL.md) | Remove AI writing patterns from prose. Use when drafting, editing, or reviewing text to eliminate predictable AI tells and produce more human-like writing. | infrasity-labs/dev-gtm-claude-skills |
| [stop-slop-stopslop](stop-slop-stopslop/SKILL.md) | Remove AI writing patterns from prose. Use when drafting, editing, or reviewing text to eliminate predictable AI tells. | hardikpandya/stop-slop |
| [technical-writing](technical-writing/SKILL.md) | Write technical documentation including API docs, architecture guides, tutorials, migration guides, and READMEs. Trigger with "write docs for", "document thi... | store original |
| [ux-writing](ux-writing/SKILL.md) | Write effective UI copy including microcopy, error messages, empty states, and CTAs. | infrasity-labs/dev-gtm-claude-skills |
| [writing-clearly-and-concisely](writing-clearly-and-concisely/SKILL.md) | Use when writing prose humans will read - documentation, commit messages, error messages, explanations, reports, or UI text. Applies Strunk's timeless rules ... | softaworks/agent-toolkit |
