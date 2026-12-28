# Content and UX Writing

Words are interface. Write to help someone understand and act, not to decorate the layout.

## Core rules

1. **Plain verbs, sentence case.** "Save changes", not "Submit" or "FINALIZE".
2. **Active voice.** "We sent a receipt" over "A receipt has been sent".
3. **One action, one label.** The button that says "Publish" produces "Published".
4. **Specific over clever.** Say what happened, what happens next and what the user can do.
5. **Short by default.** Hero subtext <=20 words; section intros <=25 words; CTA 1-4 words.
6. **No filler apology.** Errors do not say "Oops" or "Something went wrong" without details.
7. **Consistent vocabulary.** Pick "bag" or "cart" and use it everywhere.
8. **Real content first.** Real product names, prices, limits and specs. If concept data, label it.

## Voice by context

| Context | Tone |
|---|---|
| Marketing headline | Confident, concrete, benefit-led |
| Product UI labels | Neutral, short, verb-led |
| Onboarding | Encouraging, one step at a time |
| Form validation | Direct, helpful, no blame |
| Error/critical | Calm, factual, recovery-focused |
| Success/toast | Brief confirmation of what changed |
| Empty state | Invitation to act, not a mood statement |
| Legal/pricing | Precise, complete, no buried terms |

## CTA naming

| Situation | Good | Avoid |
|---|---|---|
| Primary signup | Start free trial / Create account | Get started / Submit / Go |
| Buy | Add to bag / Buy iPhone 18 Pro | Shop now (when exactly buying) |
| Save | Save changes | Update / OK |
| Publish | Publish | Done |
| Subscribe | Subscribe | Sign me up! |
| Contact | Send message / Book a call | Let's talk / Reach out |
| Explore route | View MacBook Pro / Explore lineup | Learn more (vague) |

Rules:
- One label per intent across the page.
- No duplicate CTA intents in the hero or footer.
- Do not append arrows to every button by default; icon only when it adds direction.
- Label must fit one line on desktop; shorten before widening.

## Microcopy patterns

### Errors

Formula: **what happened + why (if useful) + how to fix**.

- Bad: "Invalid input."
- Good: "Enter a valid email address, like name@example.com."
- Bad: "Payment failed."
- Good: "Your card was declined. Check the card details or try another card."

Never leak stack traces, internal codes or blame. Keep typed values after an error.

### Empty states

Formula: **what belongs here + why it matters + one action**.

- "No saved builds yet. Save a build to compare versions here." + [Create a build]
- "Your bag is empty. Add a device to preview your order." + [Explore the lineup]
- Avoid mood-only copy like "Nothing to see here."

### Loading

- "Loading your orders..." with skeleton or spinner; avoid fake progress percentages.
- For slow actions, explain what is happening and keep the page usable.

### Success / toast

- Confirm exactly what changed: "Added iPhone 18 Pro (Glacier, 512GB) to bag."
- No exclamation-mark confetti copy in serious flows.
- Toast should not be the only confirmation for important actions.

### Onboarding

- One concept per step; progress visible; skip when possible.
- Defaults should be useful; never force unnecessary setup.

## Pricing, trust and legal

- Price: currency, billing period, tax treatment, renewal, cancellation.
- Discounts: show original price, new price and condition; no fake urgency.
- Social proof: only real, attributable quotes/logos; if none, omit the section rather than invent.
- Concept/demo: state "fan-made concept" and "demo order, no payment taken" where relevant.
- Privacy/terms links must work; never finalize a purchase without terms visible.
- Testimonials: name, role/company and permission; avoid "Jane D., CEO".

## Anti-slop copy checklist

Reject or rewrite:
- Acme, Nova, Vertex, Lumen and other placeholder brand names unless provided
- Jane Doe / John Smith / "Alex, Founder"
- "Quietly in use at", "Built for teams that ship", "The future of work is here"
- invented percentages and awards ("Trusted by 10,000+ teams" with no source)
- decorative em-dashes and middle-dot label chains
- "Scroll to explore", "Peek inside", "It's giving..." as functional labels
- all-caps paragraph text
- lorem ipsum or bracketed placeholders in shipped UI
- "Oops! Something went wrong" without recovery
- "Click here", "Learn more" where a specific label is possible

## Length and localization

- Design labels for 1.5x expansion (German/locale length).
- Avoid embedding important words in images.
- Use `lang` attributes for multilingual sections; logical CSS properties for RTL.
- Use Intl.NumberFormat/DateTimeFormat in code rather than hand-formatting.
- Avoid idioms, sports metaphors and culture-specific jokes in critical flows.

## Before/after examples

| Before | After |
|---|---|
| "Submit" on signup | "Create account" |
| "Invalid credentials" | "That email and password don't match. Check them or reset your password." |
| "Error 500" | "The server didn't respond. Retry in a moment." |
| "No data" | "No invoices yet. Create your first invoice to see it here." |
| "Your bag is sad" | "Your bag is empty. Add a device to preview your order." |
| "Toggle reduced motion" | "Motion: Calm" / "Motion: Full" |

## Pre-ship checklist

- [ ] Every visible string re-read for grammar and clarity.
- [ ] Every CTA names the outcome; no duplicate intent labels.
- [ ] Errors are specific and include a recovery path.
- [ ] Empty states explain purpose + one action.
- [ ] Prices, fees, tenure and demo disclaimers are accurate.
- [ ] No placeholder names, lorem ipsum, fake metrics or dead legal links.
- [ ] Labels survive 1.5x length and mobile width.
- [ ] Success vocabulary matches action vocabulary.
- [ ] No internal jargon or unexplained abbreviations.
