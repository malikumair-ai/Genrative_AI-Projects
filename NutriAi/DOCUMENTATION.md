# NutriAI — Smart Calorie Tracking

A zero-cost, AI-powered calorie tracking web application. Log meals, track your daily calorie ring, get AI analysis — all with no backend servers, no paid subscriptions, and no data ever sold.

**Live site:** `https://trexhmza.github.io/NutriAi/` (GitHub Pages)

---

## Table of Contents

- [What It Does](#what-it-does)
- [Pages & Features](#pages--features)
- [Free Services Used](#free-services-used)
- [How Data Is Stored & Handled](#how-data-is-stored--handled)
- [AI Estimation & Analysis](#ai-estimation--analysis)
- [Security & Privacy](#security--privacy)
- [Deployment](#deployment)
- [Project Structure](#project-structure)

---

## What It Does

NutriAI is a calories-only nutrition tracker. It strips away macros, grams, percentages, and other complexity — you log what you ate and how many calories it was, and the app shows you how much of your daily budget remains.

**Core loop:**

1. Set your calorie goal via a profile questionnaire (TDEE-based calculation)
2. Log meals throughout the day (manual entry, text AI, or photo AI)
3. Watch the calorie ring deplete in real time
4. Get an AI coach analysis at the end of each day
5. Maintain streaks and see your weekly heat calendar

---

## Pages & Features

### 1. Home Page (`index.html`)
Marketing landing page with:
- Animated demo calorie ring showing meals being logged in real time
- Feature breakdown sections
- Scroll-triggered reveal animations
- CTA to create an account

### 2. Dashboard (`dashboard/index.html`)
The main command center after login:
- **Streak ribbon** — shows consecutive days with at least one logged meal
- **Calorie ring** — circular progress toward daily goal (SVG with animated stroke-dashoffset)
- **Quick Add** — inline form to log a meal in 2 taps (name, calories, slot)
- **Today's summary cards** — calories logged, meal count, streak
- **Weekly heat calendar** — GitHub-style 7-day grid showing which days met the goal (green), logged partially (amber), or were missed (dark)
- **AI Coach panel** — personalized analysis + motivational quote
- **Confetti celebration** — canvas-based particle burst when goal is hit
- **Profile questionnaire modal** — TDEE calculator collecting age, gender, height, weight, activity level, and goal (lose/maintain/gain)

### 3. Log Meal (`log/index.html`)
Detailed meal logging page:
- **Meal form** — name, calories, servings, slot (breakfast/lunch/dinner/snack), time
- **AI Estimation section** (appears when signed in):
  - Text input — describe a meal, AI estimates calories (`estimateCaloriesFromText`)
  - Photo input — Paperclip button opens device camera/file picker, sends image to vision model (`estimateCaloriesFromImage` with Llama 4 Scout)
  - Image preview with remove button
- **Today's log** — list of all logged meals with delete, grouped by slot
- **Progress ring & bar** — real-time visual of daily progress

### 4. BMI Calculator (`bmi/index.html`)
Standalone interactive tool:
- Sliders for age (10–100), height (100–250 cm), weight (20–250 kg)
- Real-time BMI score, category (underweight/normal/overweight/obese), and visual meter
- BMR calculation (Mifflin-St Jeor)
- Healthy weight range based on BMI 18.5–24.9
- Client-side only — no data sent to any server

### 5. Contact (`contact/index.html`)
Static contact form page. Currently a placeholder with email links.

### 6. Auth & Shared Components (`shared/components.js`)
Every page shares a common UI framework injected by `NutriUI`:
- **Header** — navigation pill bar with animated lamp indicator, logo, sign-in button / user menu
- **Auth modal** — email/password sign-in and sign-up via Supabase Auth
- **Settings modal** — Groq API key input (saved to Supabase + localStorage)
- **Footer** — links and social icons
- **Mobile menu** — hamburger drawer for small screens

---

## Free Services Used

Every service in this stack is free-tier or open-source. Nothing costs money to run.

| Service | What It Provides | Free Tier Limits |
|---|---|---|
| **GitHub Pages** | Static site hosting | Unlimited public repos, 1 GB storage, 100 GB bandwidth/month |
| **GitHub Actions** | CI/CD deployment pipeline | 2,000 min/month free |
| **Supabase** | PostgreSQL database + Auth | 500 MB database, 50,000 monthly active users, 2 GB bandwidth |
| **Groq API** | AI inference (Llama models) | Rate-limited free tier with `llama-3.3-70b` and `llama-4-scout-17b` |
| **Tailwind CSS** (CDN) | Utility-first CSS framework | Open-source, no charge |
| **Google Fonts** | Playfair Display, Inter, JetBrains Mono | Free for web use |
| **Material Symbols** (Google) | Icon font | Open-source, no charge |
| **jsDelivr CDN** | Supabase JS client delivery | Free open-source CDN |

### Why there is no backend server

The app is fully static — no Node.js, no Python, no server-side code. Supabase handles:
- **Authentication** (email/password sign-up, session management)
- **Database** (PostgreSQL with Row Level Security)
- All API calls from the browser go directly to Supabase (for data) or Groq (for AI). There is no intermediate backend to maintain, scale, or pay for.

---

## How Data Is Stored & Handled

### Database (Supabase PostgreSQL)

The `supabase/schema.sql` file defines four tables:

#### `profiles`
| Column | Type | Notes |
|---|---|---|
| `id` | UUID (PK) | References `auth.users.id`, auto-created on signup via trigger |
| `email` | TEXT | Copied from auth on signup |
| `avatar_url` | TEXT | Unused (avatar is static SVG) |
| `created_at` | TIMESTAMPTZ | Auto |
| `updated_at` | TIMESTAMPTZ | Auto |

Trigger `handle_new_user()` creates a row automatically when a user signs up through Supabase Auth.

#### `meals`
| Column | Type | Notes |
|---|---|---|
| `id` | BIGINT (PK, auto) | Auto-incrementing identity |
| `user_id` | UUID (FK → auth.users) | Owner of the meal |
| `name` | TEXT | Food description |
| `calories` | INTEGER | Estimated or user-entered |
| `meal_time` | TIMESTAMPTZ | Full timestamp (date + time of logging) |
| `meal_slot` | TEXT | One of: breakfast, lunch, dinner, snack |
| `tag` | TEXT | Default "Meal" |
| `created_at` | TIMESTAMPTZ | Auto |

#### `weights`
| Column | Type | Notes |
|---|---|---|
| `id` | BIGINT (PK, auto) | |
| `user_id` | UUID (FK) | |
| `weight` | DECIMAL(5,1) | In kg |
| `log_date` | DATE | Unique per user per date (upsert on conflict) |
| `created_at` | TIMESTAMPTZ | |

#### `agent_configs`
| Column | Type | Notes |
|---|---|---|
| `user_id` | UUID (PK) | |
| `llm_provider` | TEXT | Always "groq" in current code |
| `llm_model` | TEXT | e.g. "llama-3.3-70b-versatile" |
| `api_key` | TEXT | User's Groq API key (encrypted at rest by Supabase) |
| `updated_at` | TIMESTAMPTZ | |

#### `user_goals`
| Column | Type | Notes |
|---|---|---|
| `user_id` | UUID (PK) | |
| `age` | INT | |
| `gender` | TEXT | male / female |
| `height_cm` | DECIMAL(5,1) | |
| `weight_kg` | DECIMAL(5,1) | |
| `activity_level` | TEXT | sedentary / light / moderate / active / very_active |
| `goal` | TEXT | lose / maintain / gain |
| `tdee` | INT | Calculated via Mifflin-St Jeor + activity multiplier |
| `goal_calories` | INT | TDEE × goal multiplier (0.8 / 1.0 / 1.15) |
| `created_at` | TIMESTAMPTZ | |
| `updated_at` | TIMESTAMPTZ | |

### Row Level Security (RLS)

Every table has RLS enabled. Each policy is strict:

| Table | Policy | Effect |
|---|---|---|
| `profiles` | `FOR SELECT` using `auth.uid() = id` | You can only read your own profile |
| `profiles` | `FOR UPDATE` using `auth.uid() = id` | You can only update your own profile |
| `meals` | `FOR ALL` using `auth.uid() = user_id` | Full CRUD on your own meals only |
| `weights` | `FOR ALL` using `auth.uid() = user_id` | Full CRUD on your own weights only |
| `agent_configs` | `FOR SELECT` using `auth.uid() = user_id` | Read your own config |
| `agent_configs` | `FOR INSERT` with `auth.uid() = user_id` | Insert your own config |
| `agent_configs` | `FOR UPDATE` using `auth.uid() = user_id` | Update your own config |
| `user_goals` | `FOR SELECT` using `auth.uid() = user_id` | Read your own goals |
| `user_goals` | `FOR INSERT` with `auth.uid() = user_id` | Insert your own goals |
| `user_goals` | `FOR UPDATE` using `auth.uid() = user_id` | Update your own goals |

### Database access layer (`supabase/db.js`)

The `NutriDB` object wraps all Supabase calls. Key functions:

- **`getUser()` → `signUp()` → `signIn()` → `signOut()`** — Supabase Auth helpers
- **`getTodayMeals()`** — queries meals with `meal_time` between start and end of today (UTC-adjusted)
- **`getMeals()`** — all meals (for streak calculation)
- **`getWeekMeals()`** — meals from Monday to Sunday of the current week, aggregated by date for the heat calendar
- **`addMeal(meal)`** — inserts a meal with the current user ID and timestamp
- **`deleteMeal(id)`** — deletes by primary key
- **`getUserGoals()` / `saveUserGoals(input)`** — read/write the questionnaire + TDEE result
- **`getAgentConfig()` / `saveAgentConfig(config)`** — read/write the Groq API key

### Indexes

Two indexes optimize query performance:
- `idx_meals_user_date` on `(user_id, meal_time DESC)` — speeds up daily and weekly meal queries
- `idx_weights_user_date` on `(user_id, log_date DESC)` — speeds up weight history queries

### Data flow summary

```
Browser (JS) ──fetch──▶ Supabase REST API ──▶ PostgreSQL
                            │
                      Row Level Security
                      (auth.uid() check)
                            │
                      Your data only
```

No data is cached server-side. Each page load fetches fresh data from Supabase. The Groq API key is the only non-Supabase credential — it is stored in the `agent_configs` table and in `localStorage` for convenience. The key is never sent anywhere except directly to the Groq API from your browser.

---

## AI Estimation & Analysis

All AI features use the **Groq API** — a free-tier inference provider that runs open-source Llama models at high speed.

### Architecture

The `NutriAIAgent` object in `agent/agent.js` manages everything:

1. **Init** — loads the API key from three sources (fallback chain):
   - `window.NUTRIAI_GROQ_KEY` (injected at deploy time via GitHub Actions secret — for the demo/deployment key)
   - `localStorage` (for user convenience, persists across sessions)
   - `agent_configs` table in Supabase (server-side persistence)

2. **`setApiKey(key)`** — saves to localStorage + Supabase

### Feature 1: AI Coach Analysis (`generateAnalysis`)

**Model:** `llama-3.3-70b-versatile` (Groq)

**Input:** User's daily calorie goal, today's meals (grouped by slot with per-meal calorie breakdown), weight trend data.

**Prompt structure:**
- System prompt: instructs the model to act as a concise, calorie-focused nutrition AI
- User prompt: structured data dump with daily target, today's intake, meals logged, and weight trend
- Output: JSON with `analysis` (3–4 sentence summary) and `quote` (one-sentence motivational line)

**Usage:** Dashboard's AI Coach panel — refreshes when meals change or on button click.

**Example output:**
```json
{
  "analysis": "You've logged 800 of your 2,000 kcal target (40%). Your meals are well-balanced across breakfast and lunch. Try to include a protein-rich dinner to round out the day.",
  "quote": "The only bad workout is the one that didn't happen."
}
```

### Feature 2: Text Calorie Estimation (`estimateCaloriesFromText`)

**Model:** `llama-3.3-70b-versatile` (Groq)

**Prompt:** A system instruction focused on quantity-aware estimation — e.g., "12 eggs" should estimate for 12 eggs, not 1. Asks for JSON output with `foodName`, `calories` (integer), `confidence`.

**Usage:** Log Meal page — user types "bowl of oatmeal with berries" → AI fills the name and calorie fields.

### Feature 3: Image Calorie Estimation (`estimateCaloriesFromImage`)

**Model:** `meta-llama/llama-4-scout-17b-16e-instruct` (Groq — multimodal/vision model)

**Prompt:** Similar to text estimation but instructs the model to examine the image visually, count all visible food items, and estimate quantities. Outputs JSON with `foodName`, `calories`, `confidence`.

**Usage:** Log Meal page — user taps the Paperclip icon (`attach_file`), selects or captures a photo, preview appears, then AI Estimate button sends the image to the vision model.

**Image handling:**
- File input accepts `image/*` with `capture="environment"` (opens rear camera on mobile)
- Image is read as a base64 data URL via `FileReader.readAsDataURL()`
- The data URL is sent directly to Groq's multimodal endpoint (never stored on any server)
- After estimation, the preview is cleared and the meal name + calories are filled in

### Prompt design principles

All prompts share these constraints:
- **Output strictly JSON** — the code parses the model response with a regex fallback if the initial `JSON.parse` fails
- **No invented data** — the analysis prompt explicitly forbids making up numbers
- **Quantity-aware** — both estimation prompts emphasize paying attention to portion size
- **Low temperature** — `0.3` for estimation (deterministic), `0.7` for analysis (creative)

---

## Security & Privacy

- **No backend servers** — every request goes directly from your browser to Supabase or Groq
- **Supabase RLS** — a user can never read or write another user's data
- **API key** — your Groq key is stored in Supabase under RLS (visible only to you) and optionally in `localStorage` (visible only on your device)
- **Images** — photo data URLs are sent directly to Groq and never persisted on NutriAI's side
- **Authentication** — Supabase handles password hashing and session tokens; no custom auth code
- **HTTPS** — GitHub Pages serves over HTTPS by default
- **No cookies** — authentication uses Supabase's localStorage-based session (no third-party cookies)
- **No analytics** — no tracking scripts, no telemetry, no data collection

### What data is stored

| Data | Stored Where | Purpose |
|---|---|---|
| Email + password hash | Supabase Auth | Authentication |
| Meal name, calories, time, slot | `meals` table | Your food log |
| Weight entries | `weights` table | Weight tracking |
| Groq API key | `agent_configs` table + localStorage | AI features |
| Age, gender, height, weight, activity, goal | `user_goals` table | TDEE calculation |

### What data is NOT stored

- Photos submitted to AI estimation are never uploaded or stored (sent directly to Groq as base64 data URLs, in-memory only)
- No location data
- No device identifiers beyond what Supabase Auth requires
- No browsing analytics or session replay

---

## Deployment

### Pipeline (`.github/workflows/deploy.yml`)

On every push to `main`:

1. GitHub Actions checks out the repository
2. Injects the Groq API key from repository secrets into `agent/config.js`:
   ```bash
   echo "window.NUTRIAI_GROQ_KEY = '${{ secrets.GROQ_API_KEY }}';" > agent/config.js
   ```
3. Configures GitHub Pages
4. Uploads the entire repository as a static artifact
5. Deploys to GitHub Pages

### Why `agent/config.js` is gitignored

A real API key should never be committed. The example file `agent/config.example.js` is a placeholder. During CI/CD, the deploy workflow generates `agent/config.js` with the actual key from a GitHub Actions secret. For local development, users can create `agent/config.js` manually or get a key via the in-app Settings modal.

### No build step

The app is plain HTML, CSS (Tailwind via CDN), and vanilla JS. There is no bundler, no npm install, no build step. What you see in the repo is what runs in the browser (minus the injected API key).

---

## Project Structure

```
NutriAi/
├── index.html                     # Home / landing page
├── DOCUMENTATION.md               # This file
├── .gitignore
├── .github/workflows/deploy.yml   # CI/CD pipeline
├── agent/
│   ├── agent.js                   # NutriAIAgent — all AI logic
│   ├── config.example.js          # Example API key file
│   └── config.js                  # Generated at deploy time (gitignored)
├── bmi/
│   └── index.html                 # BMI calculator
├── contact/
│   └── index.html                 # Contact page
├── dashboard/
│   └── index.html                 # Main dashboard (ring, streak, heatmap, AI coach)
├── log/
│   └── index.html                 # Meal logging (form + text/photo AI estimation)
├── shared/
│   ├── avatar.svg                 # Default user avatar icon
│   └── components.js              # NutriUI — header, footer, auth, settings, modals
└── supabase/
    ├── db.js                      # NutriDB — all database operations
    ├── schema.sql                 # Full database schema + RLS policies
    └── migration_20260615_calories_only.sql  # Migration stripping macro columns
```

---

## Running Locally

1. Clone the repo and open any `.html` file in a browser
2. For authentication and database features, a Supabase project is needed:
   - Create a project at `supabase.com`
   - Run `supabase/schema.sql` in the SQL Editor
   - Update `SUPABASE_URL` and `SUPABASE_ANON_KEY` in `supabase/db.js`
   - Enable email/password auth in Supabase Auth settings
3. For AI features, get a free Groq API key at `console.groq.com` and either:
   - Set it via the in-app Settings modal, or
   - Create `agent/config.js` with `window.NUTRIAI_GROQ_KEY = 'gsk_...';`

---

## Technical Notes

- **Calorie calculation** uses the Mifflin-St Jeor equation for BMR, then applies an activity multiplier (1.2–1.9) and goal adjustment (0.8 for lose, 1.0 for maintain, 1.15 for gain)
- **Streak** counts all consecutive days from today backward with at least one logged meal (checked via `meal_time` date)
- **Heat calendar** shows Monday–Sunday of the current week with color-coded squares
- **Confetti** uses a canvas-based particle system (80 particles, 120 frames)
- **Navigation lamp** animates via `requestAnimationFrame` reading `getBoundingClientRect()` positions
- **Pill bar** is a CSS flexbox with absolute-positioned lamp indicator
- **All styling** is via Tailwind CDN (no PostCSS config, no build step)
