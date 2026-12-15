# AI development notes

Khushi Vaghela · Daily Brew · OpenAI Codex CLI

## Three issues I raised during interface review

After approving the emerald palette, I asked Codex to refine the layout. The [review request](ai-logs/09-application-ui.md#L4649) records what I observed. Codex implemented the changes and reported the [browser checks and test results](ai-logs/09-application-ui.md#L6851).

| What Codex produced | What I identified and requested | Correction and verification |
|---|---|---|
| A wide sidebar with generous vertical spacing | [I wanted navigation to occupy less space](ai-logs/09-application-ui.md#L4722). | Codex tightened navigation and adjusted the desktop sidebar to 256 px. It also checked the collapsed layout in Chrome. |
| Chat messages in oversized containers | [I flagged excessive space above the chat and overly wide messages](ai-logs/09-application-ui.md#L4744). | Codex reduced padding, sized customer messages to their content and aligned the conversation and composer. It inspected Brew Buddy at desktop and mobile widths. |
| A Support Desk dashboard that pushed the ticket controls down | [I asked to bring the queue and search controls into view sooner](ai-logs/09-application-ui.md#L4802). | Codex compacted the metrics, filters and queue. It reported an 88 px desktop metric card height and checked the Support Desk layout in Chrome. |

All three changes were implemented. The session records five emulated viewport widths and 73 passing tests. The tests check behavior. The visual assessment comes from browser inspection.

## Technical mistakes caught by Codex

- **Retrieval.** A [failed pancake test](ai-logs/06-optimized-assistant.md#L1562) showed that generic recipe wording selected coffee instructions. Codex required relevant brewing context. The unrelated recipe now selects the support fallback.
- **Routing.** [“My order was shipped”](ai-logs/06-optimized-assistant.md#L1552) triggered a status reply. Codex tightened question detection. The routing tests distinguish the statement from “Has my order shipped?”
- **SQLite.** The [first database import](ai-logs/08-order-support-system.md#L1049) rejected packed orders with missing shipment times. Codex allowed missing timestamps explicitly. Import succeeded and the constraint test still rejects a packed order with a shipment time.

These cases pass the offline suite. Codex identified and corrected them during development. The [manual scores](eval/manual_scores.csv) record two separate, unresolved omissions in the optimized answers, the Q09 refrigeration temperature and Q12 bottle size.

## Independent decision against an AI recommendation

During UI development, ChatGPT recommended a traditional coffee-inspired design using espresso brown, warm cream and beige. After reviewing the implemented interface, I decided against continuing with that colour scheme because I wanted a fresher, more modern and professional customer support application.

I chose an emerald-green visual identity and directed Codex to redesign the presentation layer while preserving the existing application functionality. After inspecting the redesigned application, I also requested more compact layouts, improved typography and reduced unnecessary whitespace.

The final design reflects my own visual preferences and usability requirements rather than simply accepting the initial AI recommendation. Codex subsequently verified the refined interface across five viewport widths, and all 73 automated tests continued to pass.

See the [UI development session](ai-logs/09-application-ui.md) for the implementation and refinement history.
