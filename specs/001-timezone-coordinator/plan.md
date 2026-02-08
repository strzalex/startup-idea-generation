# Implementation Plan: TeamTimeSync - Global Meeting Coordinator

**Branch**: `001-timezone-coordinator` | **Date**: 2026-02-08 | **Spec**: [spec.md](./spec.md)

---

## Summary

Build a **single-page React web app** that solves timezone coordination for remote teams in 10 seconds vs 10 minutes.

**Core Value**: Save team's timezones once → instantly see overlapping work hours → copy meeting invite.

**What We're Building**:
- **P1 (Week 1 MVP)**: Team config + timezone grid + copy-to-clipboard
- **P2 (Post-launch)**: Mobile optimization + Google Calendar integration
- **P3 (Future)**: Custom work hours + holiday awareness

**Key Decisions**:
- **No backend**: Pure client-side app (localStorage) for privacy and simplicity
- **No auth**: Reduces friction, data stays in browser
- **React + TypeScript**: Fast development, type safety for timezone logic
- **Vite**: Fast builds, modern tooling
- **Tailwind CSS**: Rapid UI development

---

## Technical Context

### Language & Version
- **TypeScript 5.3+** (strict mode enabled)
- **React 18.2+** (using hooks, no class components)
- **Node 20+ LTS** (development only)

### Primary Dependencies
```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "date-fns": "^3.0.0",
  "date-fns-tz": "^2.0.0",
  "uuid": "^9.0.0",
  "zustand": "^4.5.0"
}
```

**Why these choices**:
- `date-fns-tz` over moment-timezone: Smaller bundle, tree-shakeable, modern API
- `zustand` over Redux: Simpler state management, less boilerplate
- No UI library: Custom components for full control and learning

### Storage
- **localStorage**: Team configuration (< 5KB)
- **No database**: Pure client-side application
- **No cookies**: Privacy-first design

### Testing
- **Vitest**: Unit tests for timezone logic
- **React Testing Library**: Component tests
- **Playwright**: E2E tests for critical paths
- **Manual testing**: Browser compatibility (Chrome, Firefox, Safari)

### Target Platform
- **Web**: Desktop-first, mobile-responsive
- **Deployment**: Vercel (free tier)
- **Domain**: timesync.app (or similar)

### Performance Goals
- **Initial Load**: < 2 seconds on 3G
- **Time-to-Interactive**: < 3 seconds
- **Bundle Size**: < 200KB gzipped
- **Lighthouse Score**: 90+ on all metrics

### Constraints
- **Budget**: $0 (free hosting, no backend costs)
- **Timeline**: 1 week to MVP
- **Solo developer**: No team coordination needed
- **No analytics tracking**: Privacy-first (unless user opts in)

### Scale & Scope
- **Users**: 100-1000 in first month
- **Traffic**: < 10K pageviews/month
- **Data**: All client-side, no scaling concerns
- **Geographic**: Global (static CDN via Vercel)

---

## Constitution Check

Since no project constitution exists yet, we'll validate against **web app best practices**:

✅ **PASS** - Simplicity: No backend, no auth, just solves one problem
✅ **PASS** - Performance: Static site, minimal JavaScript, fast loads
✅ **PASS** - Privacy: No tracking, no data collection, no cookies
✅ **PASS** - Accessibility: Semantic HTML, keyboard navigation, ARIA labels
✅ **PASS** - Mobile-first: Responsive design, touch-friendly
✅ **PASS** - Developer Experience: TypeScript, Vite, hot reload
✅ **PASS** - Cost: Free hosting, no backend costs

**No violations** - Plan aligns with modern web development principles.

---

## Project Structure

### Documentation Structure
```
specs/001-timezone-coordinator/
├── spec.md              # ← User-focused specification (COMPLETED)
├── plan.md              # ← This file (technical implementation)
└── checklists/
    └── requirements.md  # ← Validation checklist
```

### Source Code Structure
```
teamtimesync/                    # Root directory
├── public/                      # Static assets
│   ├── favicon.ico
│   └── og-image.png             # Social sharing image
├── src/
│   ├── components/              # React components
│   │   ├── TeamConfig.tsx       # Add/edit team members
│   │   ├── TimezoneGrid.tsx     # Main timezone visualization
│   │   ├── CopyButton.tsx       # Copy meeting invite
│   │   └── Header.tsx           # App header
│   ├── lib/                     # Core logic
│   │   ├── timezone.ts          # Timezone calculations
│   │   ├── storage.ts           # localStorage wrapper
│   │   └── format.ts            # Meeting invite formatting
│   ├── types/                   # TypeScript types
│   │   └── index.ts             # TeamMember, TeamConfig, TimeSlot
│   ├── store/                   # State management
│   │   └── teamStore.ts         # Zustand store for team data
│   ├── App.tsx                  # Root component
│   ├── main.tsx                 # Entry point
│   └── index.css                # Global styles (Tailwind)
├── tests/
│   ├── unit/
│   │   ├── timezone.test.ts     # Timezone calculation tests
│   │   └── format.test.ts       # Formatting tests
│   ├── integration/
│   │   └── TimezoneGrid.test.tsx # Component integration tests
│   └── e2e/
│       └── user-flow.spec.ts    # Playwright E2E tests
├── .env.example                 # Environment variables template
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
└── README.md
```

---

## Complexity Tracking

### Potential Complexity Sources

1. **Daylight Saving Time (DST)**
   - **Risk**: Different countries transition on different dates
   - **Mitigation**: Use `date-fns-tz` which handles this via IANA database
   - **Justification**: Can't avoid - core requirement

2. **Timezone Selection UX**
   - **Risk**: 600+ timezones in IANA database overwhelming
   - **Mitigation**: Pre-filter to ~50 common timezones, add search later (P3)
   - **Justification**: Reduces cognitive load for MVP

3. **Mobile Responsive Grid**
   - **Risk**: 5+ columns hard to display on mobile
   - **Mitigation**: Horizontal scroll + sticky headers on mobile
   - **Justification**: Desktop-first MVP, mobile is P2

**No constitution violations** - Complexity is inherent to problem domain.

---

## Implementation Checklist

### Step 1: Project Setup & Core Types
**Goal**: Scaffold project with TypeScript, React, and core data types

**Tasks**:
- [ ] Run `npm create vite@latest teamtimesync -- --template react-ts`
- [ ] Install dependencies: `date-fns date-fns-tz uuid zustand`
- [ ] Install dev dependencies: `@types/uuid tailwindcss vitest`
- [ ] Configure Tailwind CSS (`npx tailwindcss init`)
- [ ] Create `src/types/index.ts` with TeamMember, TeamConfig, TimeSlot interfaces
- [ ] Set up Vitest config for testing
- [ ] Create `.env.example` for future config

**Files Created**:
- `package.json` (dependencies)
- `vite.config.ts` (build config)
- `tailwind.config.js` (styling)
- `src/types/index.ts` (TypeScript interfaces)
- `vitest.config.ts` (test setup)

**Testing**:
- [ ] Run `npm run dev` - app loads without errors
- [ ] Run `npm run build` - builds successfully
- [ ] Run `npm test` - test runner works

**Progress**: 🔴 Not started

---

### Step 2: Timezone Calculation Engine
**Goal**: Build core timezone logic with comprehensive tests

**Tasks**:
- [ ] Create `src/lib/timezone.ts`
- [ ] Implement `getTimezoneOffset(timezone: string, date: Date): number`
- [ ] Implement `isWorkHours(hour: number): boolean` (9am-5pm check)
- [ ] Implement `calculateOverlap(members: TeamMember[], date: Date): TimeSlot[]`
- [ ] Write unit tests for DST transitions (spring forward, fall back)
- [ ] Write unit tests for edge cases (midnight, date boundaries)
- [ ] Test with real timezones: PT, ET, GMT, CET, SGT

**Files Created**:
- `src/lib/timezone.ts`
- `tests/unit/timezone.test.ts`

**Testing**:
- [ ] All timezone tests pass (100% coverage)
- [ ] Test DST edge case: March 2026 spring forward
- [ ] Test across date boundaries: 11pm PT = 8am GMT+1

**Progress**: 🔴 Not started

---

### Step 3: localStorage Persistence Layer
**Goal**: Persist team configuration with error handling

**Tasks**:
- [ ] Create `src/lib/storage.ts`
- [ ] Implement `saveTeam(config: TeamConfig): void`
- [ ] Implement `loadTeam(): TeamConfig | null`
- [ ] Implement `clearTeam(): void`
- [ ] Handle localStorage quota exceeded errors
- [ ] Handle JSON parse errors (corrupted data)
- [ ] Add migration logic for future schema changes
- [ ] Write tests for save/load/clear operations

**Files Created**:
- `src/lib/storage.ts`
- `tests/unit/storage.test.ts`

**Testing**:
- [ ] Save and load team configuration
- [ ] Handle corrupted JSON gracefully
- [ ] Test quota exceeded scenario (mock localStorage)
- [ ] Verify data persists across page refresh

**Progress**: 🔴 Not started

---

### Step 4: State Management with Zustand
**Goal**: Create reactive state for team configuration

**Tasks**:
- [ ] Create `src/store/teamStore.ts`
- [ ] Define store interface: `members`, `addMember`, `removeMember`, `updateMember`
- [ ] Integrate with localStorage (persist middleware)
- [ ] Add validation: max 10 members, name required, valid timezone
- [ ] Implement `resetTeam()` for testing
- [ ] Add computed values: `hasOverlap`, `memberCount`

**Files Created**:
- `src/store/teamStore.ts`

**Testing**:
- [ ] Add member → persists to localStorage
- [ ] Remove member → updates localStorage
- [ ] Validate max 10 members enforced
- [ ] Test store reactivity (subscribers notified)

**Progress**: 🔴 Not started

---

### Step 5: Team Configuration UI Component
**Goal**: Build UI for adding/editing team members

**Tasks**:
- [ ] Create `src/components/TeamConfig.tsx`
- [ ] Add form: Name input + Timezone dropdown
- [ ] Populate dropdown with common timezones (PT, ET, GMT, CET, JST, etc.)
- [ ] Display existing team members as list
- [ ] Add edit/delete buttons per member
- [ ] Show "Add Member" button (disabled if 10 members)
- [ ] Add validation errors (empty name, duplicate member)
- [ ] Style with Tailwind CSS

**Files Created**:
- `src/components/TeamConfig.tsx`
- `tests/integration/TeamConfig.test.tsx`

**Testing**:
- [ ] Add member → appears in list
- [ ] Delete member → removed from list
- [ ] Edit member → updates in place
- [ ] Validation errors display correctly
- [ ] Max 10 members enforced

**Progress**: 🔴 Not started

---

### Step 6: Timezone Grid Visualization
**Goal**: Display side-by-side timezone comparison with overlap highlighting

**Tasks**:
- [ ] Create `src/components/TimezoneGrid.tsx`
- [ ] Build grid layout: columns = team members, rows = hours (0-23)
- [ ] Show date selector for next 7 days (horizontal tabs)
- [ ] Display each member's local time in their column
- [ ] Highlight 9am-5pm work hours in light gray
- [ ] Highlight overlapping work hours in green
- [ ] Add sticky headers (team names stay visible on scroll)
- [ ] Make grid responsive (horizontal scroll on mobile)
- [ ] Show "No overlap" message if no common hours
- [ ] Add timezone abbreviations (PST, EST, GMT, etc.)

**Files Created**:
- `src/components/TimezoneGrid.tsx`
- `tests/integration/TimezoneGrid.test.tsx`

**Testing**:
- [ ] Grid displays correctly for 5 members
- [ ] Green highlighting appears for overlapping hours
- [ ] Date navigation works (next 7 days)
- [ ] Sticky headers work on scroll
- [ ] Mobile responsive (scrollable)

**Progress**: 🔴 Not started

---

### Step 7: Copy-to-Clipboard Functionality
**Goal**: Export meeting time as formatted text

**Tasks**:
- [ ] Create `src/lib/format.ts`
- [ ] Implement `formatMeetingInvite(timeSlot: TimeSlot, members: TeamMember[]): string`
- [ ] Format: "Meeting Time: 9am PST / 12pm EST / 5pm GMT / 6pm CET / 1am SGT+1"
- [ ] Create `src/components/CopyButton.tsx`
- [ ] Implement Clipboard API with fallback (execCommand for old browsers)
- [ ] Show toast notification on successful copy
- [ ] Handle midnight time slots (show date: "Jan 15 9am PST / Jan 16 1am SGT")
- [ ] Add "Copy as Plain Text" and "Create Google Calendar Event" options

**Files Created**:
- `src/lib/format.ts`
- `src/components/CopyButton.tsx`
- `tests/unit/format.test.ts`

**Testing**:
- [ ] Formatted text copies to clipboard
- [ ] Times shown in all member timezones
- [ ] Midnight edge case handled (date notation)
- [ ] Toast notification appears
- [ ] Fallback works in unsupported browsers

**Progress**: 🔴 Not started

---

### Step 8: UI Polish & Header
**Goal**: Add app header, branding, and final touches

**Tasks**:
- [ ] Create `src/components/Header.tsx`
- [ ] Add app logo/title: "TeamTimeSync"
- [ ] Add tagline: "Find meeting times across timezones in seconds"
- [ ] Add "Clear Team" button (with confirmation dialog)
- [ ] Add "How it works" info tooltip
- [ ] Create `src/App.tsx` to compose all components
- [ ] Add loading states for initial render
- [ ] Add empty state (no team members yet)
- [ ] Improve color scheme and typography
- [ ] Add favicon and og:image for social sharing

**Files Created**:
- `src/components/Header.tsx`
- `src/App.tsx`
- `public/favicon.ico`
- `public/og-image.png`

**Testing**:
- [ ] App loads without errors
- [ ] Empty state displays when no team
- [ ] Clear team confirmation works
- [ ] Favicon appears in browser tab
- [ ] Social sharing shows og:image

**Progress**: 🔴 Not started

---

### Step 9: End-to-End Testing with Playwright
**Goal**: Test complete user flows

**Tasks**:
- [ ] Install Playwright: `npm install -D @playwright/test`
- [ ] Create `tests/e2e/user-flow.spec.ts`
- [ ] Test: Add 5 team members → View grid → Find overlap → Copy invite
- [ ] Test: Persist team config (refresh page, data still there)
- [ ] Test: Delete team member → Grid updates
- [ ] Test: Mobile viewport (horizontal scroll works)
- [ ] Test: Keyboard navigation (tab through form, press Enter to add)
- [ ] Run on Chrome, Firefox, Safari (webkit)

**Files Created**:
- `tests/e2e/user-flow.spec.ts`
- `playwright.config.ts`

**Testing**:
- [ ] All E2E tests pass on Chrome
- [ ] All E2E tests pass on Firefox
- [ ] All E2E tests pass on Safari/webkit
- [ ] Mobile viewport tests pass

**Progress**: 🔴 Not started

---

### Step 10: Deployment & Launch
**Goal**: Deploy to production and validate with real users

**Tasks**:
- [ ] Create Vercel account (free tier)
- [ ] Connect GitHub repo to Vercel
- [ ] Configure build: `npm run build`
- [ ] Set up custom domain: timesync.app (or use vercel.app subdomain)
- [ ] Test production deployment (all features work)
- [ ] Run Lighthouse audit (score 90+ on all metrics)
- [ ] Add README with setup instructions
- [ ] Create simple landing page explaining value prop
- [ ] Share on r/remotework and r/engineering_management
- [ ] Monitor for errors (add Sentry if needed)

**Files Created**:
- `vercel.json` (deployment config)
- `README.md` (updated with deployment info)

**Testing**:
- [ ] Production URL loads in < 2 seconds
- [ ] All features work on production
- [ ] Mobile responsive on real devices
- [ ] Lighthouse score 90+ (Performance, Accessibility, SEO, Best Practices)
- [ ] No console errors in production

**Progress**: 🔴 Not started

---

## Exit Criteria

### All P1 User Stories Passing
- ✅ User Story 1: Find meeting time in < 10 seconds
- ✅ User Story 2: Team config persists across sessions
- ✅ User Story 3: Copy formatted meeting invite works

### Technical Requirements Met
- ✅ All unit tests pass (90%+ coverage on `timezone.ts`, `format.ts`)
- ✅ All integration tests pass (components render correctly)
- ✅ All E2E tests pass (user flows work end-to-end)
- ✅ Lighthouse score 90+ on all metrics
- ✅ No console errors or warnings in production
- ✅ Works on Chrome, Firefox, Safari (latest versions)

### Performance Targets
- ✅ Initial page load < 2 seconds on 3G
- ✅ Time-to-interactive < 3 seconds
- ✅ Bundle size < 200KB gzipped
- ✅ Smooth 60fps scrolling on mobile

### Documentation Complete
- ✅ README with setup instructions
- ✅ Inline code comments for complex timezone logic
- ✅ User-facing "How it works" section

### Deployment Successful
- ✅ Deployed to Vercel with custom domain
- ✅ SSL certificate active (HTTPS)
- ✅ No 404 errors or broken links
- ✅ Analytics/error monitoring optional (privacy-first)

---

## Quick Reference

### Key Commands
```bash
# Development
npm run dev              # Start dev server (localhost:5173)
npm run build            # Build for production
npm run preview          # Preview production build

# Testing
npm test                 # Run unit + integration tests
npm run test:e2e         # Run Playwright E2E tests
npm run test:coverage    # Generate coverage report

# Linting
npm run lint             # ESLint
npm run format           # Prettier

# Deployment
vercel deploy            # Deploy to Vercel
```

### Important Files
- `src/lib/timezone.ts` - Core timezone logic (most complex code)
- `src/components/TimezoneGrid.tsx` - Main UI component
- `src/store/teamStore.ts` - State management

### Environment Variables
None required for MVP (all client-side)

### Useful Links
- **IANA Timezone Database**: https://www.iana.org/time-zones
- **date-fns-tz docs**: https://date-fns.org/docs/Time-Zones
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Vercel Docs**: https://vercel.com/docs

---

## Post-MVP Backlog (P2/P3)

### P2 Features (After 100 Users)
1. Mobile optimization (native app feel)
2. Google Calendar integration (create events)
3. Custom work hours per person (not everyone is 9-5)
4. Export to .ics file format

### P3 Features (Future)
1. Holiday awareness (public holidays by country)
2. Recurring meeting time finder
3. Shareable team links (no auth, just URL)
4. Multiple workspaces (different teams)
5. Slack integration (search for meeting times in Slack)

---

## Notes

### Why No Backend?
- **Faster to build**: No API, no database, no deployment complexity
- **Privacy-first**: User data never leaves their browser
- **Free to run**: No hosting costs, infinite scale via CDN
- **Simpler UX**: No signup, no login, just use it

### Why localStorage Over IndexedDB?
- **Simpler API**: Just JSON in/out
- **Sufficient storage**: Team config is < 5KB, far below 5MB limit
- **Better browser support**: Works everywhere
- **Faster**: Synchronous access, no async complexity

### Why date-fns Over moment.js?
- **Smaller bundle**: Moment.js is 70KB, date-fns is tree-shakeable
- **Modern API**: Immutable, functional, TypeScript-first
- **Active maintenance**: Moment is in maintenance mode
- **Better performance**: Faster date parsing and formatting

### DST Edge Cases to Test
1. **Spring Forward** (lose 1 hour): March 9, 2026 at 2am PT → 3am PT
2. **Fall Back** (gain 1 hour): November 1, 2026 at 2am PT → 1am PT
3. **Different DST dates**: EU changes DST on different dates than US
4. **Southern Hemisphere**: Australia DST is opposite (Oct-Apr)

---

**Implementation Status**: Ready to start Step 1
**Estimated Time**: 1 week (40 hours) for MVP
**Risk Level**: Low (no external dependencies, clear requirements)
