# Design

Skills for UX/UI design workflows including design critique, accessibility auditing, research synthesis, and design system management.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [accessibility-review](accessibility-review/) | Run a WCAG 2.1 AA accessibility audit covering contrast, keyboard navigation, and screen readers | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [design-critique](design-critique/) | Get structured design feedback on usability, visual hierarchy, and consistency | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [design-handoff](design-handoff/) | Generate developer handoff specs with layout, tokens, component props, and responsive breakpoints | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [design-system](design-system/) | Audit, document, and extend design system components with naming and accessibility standards | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [research-synthesis](research-synthesis/) | Synthesize user research into themes, insights, and prioritized recommendations | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [ux-copy](ux-copy/) | Write and review UX microcopy including error messages, empty states, and CTAs | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [user-research](user-research/) | Plan, conduct, and synthesize user research including interviews and usability tests | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [frontend-design](frontend-design/) | Translate visual designs into responsive front-end layouts with semantic HTML and CSS | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [wireframing](wireframing/) | Create low-fidelity wireframes and information architecture diagrams for early-stage concepts | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [component-library](component-library/) | Build and maintain reusable UI component libraries with documentation and usage guidelines | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all design skills:
```bash
./scripts/install.sh --category design
```

Or install individual skills:
```bash
cp skills/design/accessibility-review/SKILL.md ~/.claude/commands/accessibility-review.md
```

<!-- skills-index:start -->
## Full Skill Index (125)

| Skill | What it does | Source |
|---|---|---|
| [a-b-test-design](a-b-test-design/SKILL.md) | Design rigorous A/B tests with hypotheses, variants, metrics, and sample size calculations. | infrasity-labs/dev-gtm-claude-skills |
| [accessibility-audit](accessibility-audit/SKILL.md) | Conduct a comprehensive accessibility audit against WCAG guidelines with severity ratings and remediation steps. | infrasity-labs/dev-gtm-claude-skills |
| [accessibility-compliance](accessibility-compliance/SKILL.md) | Implement WCAG 2.2 compliant interfaces with mobile accessibility, inclusive design patterns, and assistive technology support. Use when auditing accessibili... | wshobson/agents |
| [accessibility-review](accessibility-review/SKILL.md) | Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a desig... | store original |
| [accessibility-test-plan](accessibility-test-plan/SKILL.md) | Create accessibility testing plans covering assistive technologies and WCAG criteria. | infrasity-labs/dev-gtm-claude-skills |
| [aesthetic-usability](aesthetic-usability/SKILL.md) | Apply the Aesthetic-Usability Effect - visually consistent, polished interfaces are perceived as more usable. | infrasity-labs/dev-gtm-claude-skills |
| [affinity-diagram](affinity-diagram/SKILL.md) | Organize qualitative research data into an affinity diagram with themes, clusters, and insight statements. Use when synthesizing large amounts of qualitative... | infrasity-labs/dev-gtm-claude-skills |
| [animation-principles](animation-principles/SKILL.md) | Apply animation principles to UI motion for purposeful, polished interactions. | infrasity-labs/dev-gtm-claude-skills |
| [anydesign](anydesign/SKILL.md) | Analyze images, websites, and Figma files to extract their design and generate a `design.md` with token system, component inventory, and reconstruction notes... | infrasity-labs/dev-gtm-claude-skills |
| [business-design](business-design/SKILL.md) | A practitioner's toolkit for thinking and communicating as a designer in a business context - reading financials, mapping competitive landscapes, and defendi... | infrasity-labs/dev-gtm-claude-skills |
| [card-sort-analysis](card-sort-analysis/SKILL.md) | Analyze card sorting results to inform information architecture and navigation structure. Use after conducting open or closed card sort studies. | infrasity-labs/dev-gtm-claude-skills |
| [case-study](case-study/SKILL.md) | Craft portfolio-ready case studies that tell the story of a design project. | infrasity-labs/dev-gtm-claude-skills |
| [click-test-plan](click-test-plan/SKILL.md) | Design click/first-click tests to evaluate navigation and information findability. | infrasity-labs/dev-gtm-claude-skills |
| [color-system](color-system/SKILL.md) | Build a comprehensive color system with palette generation, semantic mapping, and accessibility compliance. | infrasity-labs/dev-gtm-claude-skills |
| [competitive-analysis](competitive-analysis/SKILL.md) | Conduct a structured competitive analysis comparing UX patterns, features, strengths, and gaps across rival products. | infrasity-labs/dev-gtm-claude-skills |
| [component-library](component-library/SKILL.md) | Build and document component libraries. Props API, variants, states, usage examples, and Storybook integration. Use when creating a new component library, do... | store original |
| [component-spec](component-spec/SKILL.md) | Write a detailed component specification including props, states, variants, accessibility requirements, and usage guidelines. | infrasity-labs/dev-gtm-claude-skills |
| [content-strategy-infra](content-strategy-infra/SKILL.md) | Define what content a product needs, how it should be structured, and who owns it. | infrasity-labs/dev-gtm-claude-skills |
| [critique-affordance](critique-affordance/SKILL.md) | Critique a screen's interactive affordances - what looks clickable, state visibility, CTA clarity, and action discoverability. | infrasity-labs/dev-gtm-claude-skills |
| [critique-brand-consistency](critique-brand-consistency/SKILL.md) | Critique a screen's brand consistency against mood.md, voice.md, and tokens.md. | infrasity-labs/dev-gtm-claude-skills |
| [critique-color](critique-color/SKILL.md) | Critique a screen's colour usage - contrast ratios, palette coherence, semantic meaning, and colour accessibility. | infrasity-labs/dev-gtm-claude-skills |
| [critique-composition](critique-composition/SKILL.md) | Critique a screen's composition - balance, whitespace, rhythm, and gestalt principles. | infrasity-labs/dev-gtm-claude-skills |
| [critique-information-density](critique-information-density/SKILL.md) | Critique a screen's information density - cognitive load, content prioritisation, scanning patterns, and progressive disclosure. | infrasity-labs/dev-gtm-claude-skills |
| [critique-typography](critique-typography/SKILL.md) | Critique a screen's typography - scale usage, readability, consistency, and token compliance. | infrasity-labs/dev-gtm-claude-skills |
| [critique-visual-hierarchy](critique-visual-hierarchy/SKILL.md) | Critique a screen's visual hierarchy - entry point, eye flow, weight distribution, and emphasis. | infrasity-labs/dev-gtm-claude-skills |
| [dark-mode-design](dark-mode-design/SKILL.md) | Design effective dark mode interfaces with proper color adaptation, contrast, and elevation. | infrasity-labs/dev-gtm-claude-skills |
| [data-visualization](data-visualization/SKILL.md) | Design clear, accessible data visualizations with appropriate chart selection and styling. | infrasity-labs/dev-gtm-claude-skills |
| [design-brief](design-brief/SKILL.md) | Write a comprehensive design brief that defines the problem space, constraints, audience, and success criteria. | infrasity-labs/dev-gtm-claude-skills |
| [design-critique](design-critique/SKILL.md) | Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of thi... | store original |
| [design-critique-infra](design-critique-infra/SKILL.md) | Facilitate structured design critiques with clear feedback frameworks and actionable outcomes. | infrasity-labs/dev-gtm-claude-skills |
| [design-debt-audit](design-debt-audit/SKILL.md) | Identify, categorize, and prioritize accumulated design inconsistencies and structural problems across a product. | infrasity-labs/dev-gtm-claude-skills |
| [design-handoff](design-handoff/SKILL.md) | Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component p... | store original |
| [design-impact-reporting](design-impact-reporting/SKILL.md) | Communicate design's contribution to business and user outcomes in terms that resonate with stakeholders. | infrasity-labs/dev-gtm-claude-skills |
| [design-negotiation](design-negotiation/SKILL.md) | Advocate for design quality, scope, and time with cross-functional partners and leadership using evidence and shared goals. | infrasity-labs/dev-gtm-claude-skills |
| [design-principles](design-principles/SKILL.md) | Define a set of actionable design principles that guide decision-making and resolve trade-offs. | infrasity-labs/dev-gtm-claude-skills |
| [design-qa-checklist](design-qa-checklist/SKILL.md) | Create QA checklists for verifying design implementation accuracy. | infrasity-labs/dev-gtm-claude-skills |
| [design-rationale](design-rationale/SKILL.md) | Write clear design rationale connecting decisions to user needs, business goals, and principles. | infrasity-labs/dev-gtm-claude-skills |
| [design-review-process](design-review-process/SKILL.md) | Establish design review gates with criteria, checklists, and approval workflows. | infrasity-labs/dev-gtm-claude-skills |
| [design-sprint-plan](design-sprint-plan/SKILL.md) | Plan and facilitate design sprints from challenge framing through prototype testing. | infrasity-labs/dev-gtm-claude-skills |
| [design-system](design-system/SKILL.md) | Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for ... | store original |
| [design-system-adoption](design-system-adoption/SKILL.md) | Create adoption strategies and materials to drive design system usage across teams. | infrasity-labs/dev-gtm-claude-skills |
| [design-system-governance](design-system-governance/SKILL.md) | Define how a design system evolves - contribution models, versioning, change management, and deprecation. | infrasity-labs/dev-gtm-claude-skills |
| [design-system-patterns](design-system-patterns/SKILL.md) | Build scalable design systems with design tokens, theming infrastructure, and component architecture patterns. Use when creating design tokens, implementing ... | wshobson/agents |
| [design-system-starter](design-system-starter/SKILL.md) | Create and evolve design systems with design tokens, component architecture, accessibility guidelines, and documentation templates. Ensures consistent, scala... | softaworks/agent-toolkit |
| [design-token](design-token/SKILL.md) | Define and organize design tokens (color, spacing, typography, elevation) with naming conventions and usage guidance. | infrasity-labs/dev-gtm-claude-skills |
| [design-token-audit](design-token-audit/SKILL.md) | Audit design token usage across a product for consistency and coverage. | infrasity-labs/dev-gtm-claude-skills |
| [diary-study-plan](diary-study-plan/SKILL.md) | Design a diary study plan with prompts, duration, participant criteria, and analysis framework. Use when you need to understand user behavior over time in na... | infrasity-labs/dev-gtm-claude-skills |
| [documentation-template](documentation-template/SKILL.md) | Generate structured documentation templates for components, patterns, or guidelines within a design system. | infrasity-labs/dev-gtm-claude-skills |
| [doherty-threshold](doherty-threshold/SKILL.md) | Apply the Doherty Threshold - keep system response times under 400ms to maintain user flow and perceived performance. | infrasity-labs/dev-gtm-claude-skills |
| [draw-io](draw-io/SKILL.md) | draw.io diagram creation, editing, and review. Use for .drawio XML editing, PNG conversion, layout adjustment, and AWS icon usage. | softaworks/agent-toolkit |
| [empathy-map](empathy-map/SKILL.md) | Build a 4-quadrant empathy map (Says, Thinks, Does, Feels) to synthesize user research into actionable insights. Use when you need to quickly capture and sha... | infrasity-labs/dev-gtm-claude-skills |
| [error-handling-ux](error-handling-ux/SKILL.md) | Design error prevention, detection, and recovery experiences. | infrasity-labs/dev-gtm-claude-skills |
| [excalidraw](excalidraw/SKILL.md) | Use when working with *.excalidraw or *.excalidraw.json files, user mentions diagrams/flowcharts, or requests architecture visualization - delegates all Exca... | softaworks/agent-toolkit |
| [experience-map](experience-map/SKILL.md) | Create a holistic experience map showing the full ecosystem of user touchpoints, channels, and relationships. | infrasity-labs/dev-gtm-claude-skills |
| [feedback-patterns](feedback-patterns/SKILL.md) | Design system feedback for user actions including confirmations, status updates, and notifications. | infrasity-labs/dev-gtm-claude-skills |
| [fitts-law](fitts-law/SKILL.md) | Apply Fitts's Law to size and position interactive targets for fast, accurate interaction. | infrasity-labs/dev-gtm-claude-skills |
| [form-design](form-design/SKILL.md) | Design forms that minimize friction, prevent errors, and guide users to successful completion. | infrasity-labs/dev-gtm-claude-skills |
| [frontend-design](frontend-design/SKILL.md) | Implement frontend designs with CSS architecture, responsive layouts, animations, and component styling. Use when translating designs to code, building respo... | store original |
| [frontend-slides](frontend-slides/SKILL.md) | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a... | zarazhangrui/frontend-slides |
| [gesture-patterns](gesture-patterns/SKILL.md) | Design gesture-based interactions for touch and pointer devices. | infrasity-labs/dev-gtm-claude-skills |
| [handoff-spec](handoff-spec/SKILL.md) | Create developer handoff specifications with measurements, behaviors, assets, and edge cases. | infrasity-labs/dev-gtm-claude-skills |
| [heuristic-evaluation](heuristic-evaluation/SKILL.md) | Conduct expert heuristic evaluations using Nielsen's heuristics and domain-specific criteria. | infrasity-labs/dev-gtm-claude-skills |
| [hicks-law](hicks-law/SKILL.md) | Apply Hick's Law to reduce decision time by limiting the number of simultaneous choices presented to users. | infrasity-labs/dev-gtm-claude-skills |
| [icon-system](icon-system/SKILL.md) | Create an icon system specification covering grid, sizing, naming, categories, and implementation guidance. | infrasity-labs/dev-gtm-claude-skills |
| [illustration-style](illustration-style/SKILL.md) | Define an illustration style guide with visual language, color usage, and application rules. | infrasity-labs/dev-gtm-claude-skills |
| [information-architecture](information-architecture/SKILL.md) | Design the structure, hierarchy, and navigation model for a product's content and features. | infrasity-labs/dev-gtm-claude-skills |
| [interaction-design](interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions, implementing loadi... | wshobson/agents |
| [interface-design](interface-design/SKILL.md) | Craft-first interface design for dashboards, admin panels, SaaS apps, tools, settings pages, data interfaces, and interactive products. Use when designing, b... | infrasity-labs/dev-gtm-claude-skills |
| [interfaces-that-feel](interfaces-that-feel/SKILL.md) | Apply an emotional resonance lens to any UI. Use when a design is technically correct but flat - to identify what's missing and prescribe specific changes at... | infrasity-labs/dev-gtm-claude-skills |
| [interview-script](interview-script/SKILL.md) | Create a structured user interview script with warm-up, core exploration, and wrap-up sections. Use when preparing for user research interviews to ensure con... | infrasity-labs/dev-gtm-claude-skills |
| [jobs-to-be-done](jobs-to-be-done/SKILL.md) | Map user Jobs-to-Be-Done with functional, emotional, and social dimensions plus outcome expectations. Use when reframing product decisions around user motiva... | infrasity-labs/dev-gtm-claude-skills |
| [journey-map](journey-map/SKILL.md) | Create an end-to-end user journey map with stages, touchpoints, emotions, pain points, and opportunity areas. Use when mapping the full user experience for a... | infrasity-labs/dev-gtm-claude-skills |
| [law-of-common-region](law-of-common-region/SKILL.md) | Apply the Law of Common Region to group elements using containers, backgrounds, and boundaries. | infrasity-labs/dev-gtm-claude-skills |
| [law-of-proximity](law-of-proximity/SKILL.md) | Apply the Law of Proximity to group related elements through spatial relationships. | infrasity-labs/dev-gtm-claude-skills |
| [layout-grid](layout-grid/SKILL.md) | Define responsive layout grid systems with columns, gutters, margins, and breakpoint behavior. | infrasity-labs/dev-gtm-claude-skills |
| [loading-states](loading-states/SKILL.md) | Design loading, skeleton, and progressive content reveal patterns. | infrasity-labs/dev-gtm-claude-skills |
| [localization-design](localization-design/SKILL.md) | Design interfaces that adapt gracefully to multiple languages, writing directions, and cultural contexts. | infrasity-labs/dev-gtm-claude-skills |
| [marp-slide](marp-slide/SKILL.md) | Create professional Marp presentation slides with 7 beautiful themes (default, minimal, colorful, dark, gradient, tech, business). Use when users request sli... | softaworks/agent-toolkit |
| [mermaid-diagrams](mermaid-diagrams/SKILL.md) | Comprehensive guide for creating software diagrams using Mermaid syntax. Use when users need to create, visualize, or document software through diagrams incl... | softaworks/agent-toolkit |
| [metrics-definition](metrics-definition/SKILL.md) | Define UX metrics and KPIs that connect design decisions to measurable business and user outcomes. | infrasity-labs/dev-gtm-claude-skills |
| [micro-interaction-spec](micro-interaction-spec/SKILL.md) | Specify micro-interactions with trigger, rules, feedback, and loop/mode definitions. | infrasity-labs/dev-gtm-claude-skills |
| [millers-law](millers-law/SKILL.md) | Apply Miller's Law - chunk information into groups of ~4 to work within working memory limits. | infrasity-labs/dev-gtm-claude-skills |
| [mobile-android-design](mobile-android-design/SKILL.md) | Master Material Design 3 and Jetpack Compose patterns for building native Android apps. Use when designing Android interfaces, implementing Compose UI, or fo... | wshobson/agents |
| [mobile-ios-design](mobile-ios-design/SKILL.md) | Master iOS Human Interface Guidelines and SwiftUI patterns for building native iOS apps. Use when designing iOS interfaces, implementing SwiftUI views, or en... | wshobson/agents |
| [motion-system](motion-system/SKILL.md) | Define a motion system with duration tokens, easing vocabulary, and reduced-motion handling for consistent animation across a product. | infrasity-labs/dev-gtm-claude-skills |
| [naming-convention](naming-convention/SKILL.md) | Establish a naming convention system for design elements, components, and tokens with clear rules and examples. | infrasity-labs/dev-gtm-claude-skills |
| [navigation-patterns](navigation-patterns/SKILL.md) | Select and design navigation patterns that match product structure, user tasks, and platform conventions. | infrasity-labs/dev-gtm-claude-skills |
| [north-star-vision](north-star-vision/SKILL.md) | Articulate a compelling north-star product vision that aligns teams and inspires strategic design decisions. | infrasity-labs/dev-gtm-claude-skills |
| [onboarding-design](onboarding-design/SKILL.md) | Design first-run experiences that get users to value quickly without overwhelming them. | infrasity-labs/dev-gtm-claude-skills |
| [opportunity-framework](opportunity-framework/SKILL.md) | Identify, evaluate, and prioritize design opportunities using impact-effort frameworks and strategic criteria. | infrasity-labs/dev-gtm-claude-skills |
| [pattern-library](pattern-library/SKILL.md) | Structure a pattern library entry with problem context, solution pattern, usage examples, and related patterns. | infrasity-labs/dev-gtm-claude-skills |
| [presentation-deck](presentation-deck/SKILL.md) | Structure compelling design presentations for stakeholders, reviews, and showcases. | infrasity-labs/dev-gtm-claude-skills |
| [prototype-strategy](prototype-strategy/SKILL.md) | Choose the right prototyping fidelity and method for the design question. | infrasity-labs/dev-gtm-claude-skills |
| [react-native-design](react-native-design/SKILL.md) | Master React Native styling, navigation, and Reanimated animations for cross-platform mobile development. Use when building React Native apps, implementing n... | wshobson/agents |
| [readable-measure](readable-measure/SKILL.md) | Set optimal line lengths for readability across typography scales and responsive layouts. | infrasity-labs/dev-gtm-claude-skills |
| [research-repository](research-repository/SKILL.md) | Build and maintain a research repository that makes findings findable, reusable, and cumulative across the organization. | infrasity-labs/dev-gtm-claude-skills |
| [research-synthesis](research-synthesis/SKILL.md) | Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support t... | store original |
| [responsive-design](responsive-design/SKILL.md) | Design adaptive layouts and interactions that work across all screen sizes and input methods. | infrasity-labs/dev-gtm-claude-skills |
| [responsive-design-wsh](responsive-design-wsh/SKILL.md) | Implement modern responsive layouts using container queries, fluid typography, CSS Grid, and mobile-first breakpoint strategies. Use when building adaptive i... | wshobson/agents |
| [search-ux](search-ux/SKILL.md) | Design search experiences that help users find what they need, recover from failure, and refine results. | infrasity-labs/dev-gtm-claude-skills |
| [service-blueprint](service-blueprint/SKILL.md) | Map the end-to-end service delivery system including frontstage actions, backstage processes, and supporting infrastructure. | infrasity-labs/dev-gtm-claude-skills |
| [spacing-system](spacing-system/SKILL.md) | Create a consistent spacing system based on a base unit with contextual application rules. | infrasity-labs/dev-gtm-claude-skills |
| [stakeholder-alignment](stakeholder-alignment/SKILL.md) | Create stakeholder alignment artifacts including responsibility matrices, decision frameworks, and communication plans. | infrasity-labs/dev-gtm-claude-skills |
| [state-machine](state-machine/SKILL.md) | Model complex UI behavior as finite state machines with states, events, and transitions. | infrasity-labs/dev-gtm-claude-skills |
| [summarize-interview](summarize-interview/SKILL.md) | Summarize a user interview transcript into structured insights with key themes, quotes, and action items. Use after conducting user interviews to extract and... | infrasity-labs/dev-gtm-claude-skills |
| [survey-design](survey-design/SKILL.md) | Design surveys that collect reliable, unbiased quantitative data to validate hypotheses and measure user attitudes at scale. | infrasity-labs/dev-gtm-claude-skills |
| [team-workflow](team-workflow/SKILL.md) | Design team workflows covering task management, collaboration rituals, and tooling. | infrasity-labs/dev-gtm-claude-skills |
| [test-scenario](test-scenario/SKILL.md) | Generates structured usability test scenarios with realistic tasks, success criteria, and facilitation notes - ready to run with real participants or in a mo... | infrasity-labs/dev-gtm-claude-skills |
| [theming-system](theming-system/SKILL.md) | Design a theming architecture that supports brand variants, dark mode, and high-contrast modes with token mapping. | infrasity-labs/dev-gtm-claude-skills |
| [typography-scale](typography-scale/SKILL.md) | Create a modular typography scale with size, weight, and line-height relationships. | infrasity-labs/dev-gtm-claude-skills |
| [usability-test-plan](usability-test-plan/SKILL.md) | Design a usability test plan with tasks, success metrics, participant criteria, and facilitation guide. Use when planning moderated or unmoderated usability ... | infrasity-labs/dev-gtm-claude-skills |
| [user-flow-diagram](user-flow-diagram/SKILL.md) | Create user flow diagrams showing paths, decisions, and branch logic. | infrasity-labs/dev-gtm-claude-skills |
| [user-persona](user-persona/SKILL.md) | Create refined user personas from research data with demographics, goals, frustrations, and behavioral patterns. Use when synthesizing user research into act... | infrasity-labs/dev-gtm-claude-skills |
| [user-research](user-research/SKILL.md) | Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", o... | store original |
| [ux-copy](ux-copy/SKILL.md) | Write or review UX copy -- microcopy, error messages, empty states, CTAs, confirmation dialogs, onboarding text. Trigger with "write copy for", "what should ... | store original |
| [ux-researcher-designer](ux-researcher-designer/SKILL.md) | UX research and design toolkit for Senior UX Designer/Researcher including data-driven persona generation, journey mapping, usability testing frameworks, and... | infrasity-labs/dev-gtm-claude-skills |
| [ux-writing-infra](ux-writing-infra/SKILL.md) | Write effective UI copy including microcopy, error messages, empty states, and CTAs. | infrasity-labs/dev-gtm-claude-skills |
| [version-control-strategy](version-control-strategy/SKILL.md) | Define version control strategies for design files, components, and libraries. | infrasity-labs/dev-gtm-claude-skills |
| [visual-design-foundations](visual-design-foundations/SKILL.md) | Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use when establishing design tokens, building ... | wshobson/agents |
| [visual-explainer](visual-explainer/SKILL.md) | Generate self-contained HTML visual explanations for systems, code changes, plans, data, and technical concepts. Use for diagrams, architecture overviews, di... | nicobailon/visual-explainer |
| [visual-hierarchy](visual-hierarchy/SKILL.md) | Establish clear visual hierarchy through size, weight, color, spacing, and positioning. | infrasity-labs/dev-gtm-claude-skills |
| [von-restorff-effect](von-restorff-effect/SKILL.md) | Apply the Von Restorff Effect to make the most important element distinctly different from its surroundings. | infrasity-labs/dev-gtm-claude-skills |
| [web-component-design](web-component-design/SKILL.md) | Master React, Vue, and Svelte component patterns including CSS-in-JS, composition strategies, and reusable component architecture. Use when building UI compo... | wshobson/agents |
| [wireframe-spec](wireframe-spec/SKILL.md) | Specify wireframe layouts with content priority, component placement, and annotation. | infrasity-labs/dev-gtm-claude-skills |
| [wireframing](wireframing/SKILL.md) | Create wireframes and low-fidelity mockups. Information architecture, layout patterns, user flows, and content hierarchy. Use when exploring layout options b... | store original |
