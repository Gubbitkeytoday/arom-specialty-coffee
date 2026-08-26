# ARÓM System Architecture Specification

## 🏗️ 1. High-Level Architectural Design

**ARÓM Specialty Coffee Roasters** follows a **Static Site Generator (SSG) Compilation Model** combined with **Zero-Dependency Vanilla Client Run Time**.

```mermaid
graph TD
    subgraph PythonSSG["1. Python Build Pipeline (src/build.py)"]
        Chrome["Chrome Shell Generator (src/chrome.py)"]
        Pages["Page Content Generators (src/p_*.py)"]
        JSONLDGen["Schema.org JSON-LD Generator"]
        HTMLDist[("Production HTML Artifacts (8 Pages)")]
    end

    subgraph ClientLayer["2. Zero-Dependency Client Runtime (assets/js/main.js)"]
        i18nState["Bilingual Switcher (lang-th / lang-en)"]
        V60TimerState["Precision V60 Pulse-Pour Timer"]
        OpeningState["Clock-Driven Opening Hours Engine"]
        FilterState["36-Item Live Menu & Origin Filter"]
    end

    subgraph DeliveryTier["3. Edge Ingress & CDN Layer"]
        Edge["Cloudflare Pages / GitHub Pages"]
        CachePolicy["Immutable Static Asset Caching"]
    end

    Chrome --> JSONLDGen
    Pages --> Chrome
    Chrome --> HTMLDist
    HTMLDist --> Edge --> CachePolicy
    
    CachePolicy --> ClientLayer
```

---

## 🌐 2. Zero-CLS Bilingual (TH/EN) State Machine

Language switching operates purely via CSS attribute selectors:

```css
/* assets/css/base.css */
html[lang="th"] .lang-en { display: none !important; }
html[lang="en"] .lang-th { display: none !important; }
```

### `<noscript>` Graceful Degradation
If JavaScript is disabled, a default `<style>` tag renders Thai content seamlessly without broken layouts or blank pages.

---

## ☕ 3. Precision V60 Pour-Over Timer Algorithm

```mermaid
stateDiagram-v2
    [*] --> Idle: User views Journal page
    Idle --> Blooming: User clicks Start
    
    state Blooming {
        BloomWater: 50g water infusion
        BloomCountdown: 0:00 to 0:45 (Audio tick every 15s)
    }
    
    Blooming --> FirstPour: At 0:45
    
    state FirstPour {
        PourWater1: Spiral pour to 150g
        PourCountdown1: 0:45 to 1:15
    }
    
    FirstPour --> SecondPour: At 1:15
    
    state SecondPour {
        PourWater2: Center pour to 250g
        PourCountdown2: 1:15 to 1:45
    }
    
    SecondPour --> Drawdown: At 1:45
    
    state Drawdown {
        DrawdownWait: Settling bed (1:45 to 2:30)
    }
    
    Drawdown --> Finished: Extraction Complete
    Finished --> Idle: Reset Timer
```

---

## ⏰ 4. Real-Time Branch Operating Status Engine

The opening status calculation compares current simulated time against branch operating rules in `Asia/Bangkok` timezone:

$$\text{IsOpen} = (\text{CurrentDay} \in \text{OpenDays}) \land (\text{OpenTime} \le \text{CurrentTime} < \text{CloseTime})$$

- If $\text{CloseTime} - \text{CurrentTime} \le 30\,\text{min}$, displays amber `Closing Soon` badge.
- If $\text{CurrentTime} < \text{OpenTime}$, displays next scheduled opening time.
