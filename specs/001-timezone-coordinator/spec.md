# Feature Specification: TeamTimeSync - Global Meeting Coordinator

**Feature Branch**: `001-timezone-coordinator`
**Created**: 2026-02-08
**Status**: Draft
**Priority**: P1 (MVP)
**Input**: User description: "I manage a team across SF, NYC, London, Berlin, and Singapore. Every time someone suggests 'let's meet next week' I have to: 1) Open worldtimebuddy.com 2) Type in all 5 cities 3) Find a 1-hour window where everyone is awake 4) Convert back to my timezone to send the calendar invite. This happens 4-5 times per day and takes 5-10 minutes each time."

## Problem Statement

Remote team managers waste **30-40 minutes per day** performing manual timezone coordination when scheduling meetings across global teams. Current solutions (worldtimebuddy.com, Google Calendar timezone features) require:
- Re-entering team member timezones for every search
- Manual visual scanning for overlapping work hours
- Multiple conversions between timezones
- Separate tools for creating calendar invites

This friction kills spontaneous collaboration and creates scheduling anxiety.

**Target Users**:
- Engineering managers with 5+ direct reports across 3+ timezones
- Product managers coordinating with global stakeholders
- Startup founders with distributed teams
- Anyone scheduling recurring cross-timezone meetings

**Success Metric**: Reduce 10 minutes of timezone coordination to 10 seconds

---

## User Scenarios & Testing

### User Story 1 - Quick Team Meeting Finder (Priority: P1)

**As a** remote engineering manager
**I need to** find an available meeting time across my team's timezones in under 30 seconds
**So that** I don't waste 10 minutes per meeting on timezone math

**Why this priority**: Core value proposition. Without this, the product has no reason to exist. This is the main pain point validated by 25 HN mentions.

**Independent Test**:
1. Open the app
2. Add 5 team members with timezones: SF (UTC-8), NYC (UTC-5), London (UTC+0), Berlin (UTC+1), Singapore (UTC+8)
3. Click "Find Meeting Time"
4. Verify you can identify a 1-hour overlap window within 10 seconds

**Acceptance Scenarios**:

1. **Given** I have configured my team with 5 members across different timezones
   **When** I view the "Find Meeting Time" dashboard
   **Then** I see a side-by-side comparison of the next 7 days showing each member's local time

2. **Given** I am viewing the timezone comparison grid
   **When** I look for overlapping work hours (9am-5pm local time)
   **Then** overlapping hours are highlighted in green, making them immediately visible

3. **Given** I have identified a suitable meeting time
   **When** I click on that time slot
   **Then** I get a formatted meeting invite text showing the time in all team members' timezones

4. **Given** I need to schedule for a specific day
   **When** I navigate to that day in the 7-day view
   **Then** the timezone grid updates to show that specific day's hours

**Edge Cases**:
- Team members in timezones with no overlap (e.g., Australia + Europe)
- Daylight Saving Time transitions affecting different members on different dates
- Time slots near midnight that span two calendar days

---

### User Story 2 - Persistent Team Configuration (Priority: P1)

**As a** manager with a stable team
**I need to** save my team's timezone configuration
**So that** I don't have to re-enter it every time I need to schedule a meeting

**Why this priority**: Without persistence, users must re-enter data every visit, destroying the time-saving value proposition.

**Independent Test**:
1. Add 5 team members with timezones
2. Close the browser
3. Return to the app
4. Verify the team configuration is still present

**Acceptance Scenarios**:

1. **Given** I have added team members to my team
   **When** I return to the app after closing it
   **Then** my team configuration is automatically loaded

2. **Given** I have multiple browser tabs open
   **When** I update my team in one tab
   **Then** the changes are reflected in other tabs (via localStorage)

3. **Given** I need to modify my team
   **When** I click "Edit Team"
   **Then** I can add, remove, or update team member timezones

**Edge Cases**:
- localStorage quota exceeded (max 5MB)
- Browser privacy mode preventing storage
- Data corruption requiring reset

---

### User Story 3 - Copy-Paste Calendar Invite (Priority: P1)

**As a** meeting organizer
**I need to** copy a formatted meeting time showing all timezones
**So that** I can paste it into Slack/email/calendar without manual conversion

**Why this priority**: Final step in the workflow. Without easy export, users still need to manually create invites, reducing value.

**Independent Test**:
1. Find an overlapping time slot
2. Click "Copy Invite"
3. Paste into a text editor
4. Verify the format includes all timezones and is readable

**Acceptance Scenarios**:

1. **Given** I have selected a meeting time
   **When** I click "Copy to Clipboard"
   **Then** formatted text is copied showing the time in all team members' timezones

2. **Given** I have copied the meeting time
   **When** I paste it into Slack or email
   **Then** the format is clear and professional (e.g., "Meeting Time: 9am PST / 12pm EST / 5pm GMT / 6pm CET / 1am SGT+1")

3. **Given** I need a Google Calendar link
   **When** I click "Create Calendar Event"
   **Then** I get a pre-filled Google Calendar link with correct start time and timezone info

**Edge Cases**:
- Very long team names causing formatting issues
- Clipboard API not supported (fallback to manual selection)
- Times that span midnight requiring date notation

---

### User Story 4 - Mobile-Friendly View (Priority: P2)

**As a** manager on-the-go
**I need to** access the timezone coordinator on my phone
**So that** I can schedule meetings while away from my desk

**Why this priority**: Important for usability but not blocking MVP launch. Many users schedule from desktop.

**Independent Test**:
1. Open the app on a mobile browser
2. Verify the timezone grid is readable and scrollable
3. Test copying meeting times on mobile

**Acceptance Scenarios**:

1. **Given** I am on a mobile device
   **When** I view the timezone grid
   **Then** it displays in a mobile-optimized layout (stacked or horizontally scrollable)

2. **Given** I am viewing on mobile
   **When** I tap on a time slot
   **Then** the copy/calendar actions are easily accessible

**Edge Cases**:
- Very small screens (< 320px width)
- Touch targets too small for fingers
- Horizontal scrolling with many team members

---

### User Story 5 - Timezone Search by City (Priority: P3)

**As a** user setting up my team
**I need to** search for timezones by city name
**So that** I don't have to know the formal timezone identifier

**Why this priority**: Nice-to-have for UX polish, but dropdown of common timezones is sufficient for MVP.

**Independent Test**:
1. Click "Add Team Member"
2. Start typing a city name (e.g., "San Fra")
3. Verify timezone suggestions appear (e.g., "America/Los_Angeles")

**Acceptance Scenarios**:

1. **Given** I am adding a team member
   **When** I type a city name in the timezone field
   **Then** relevant timezone options are suggested

2. **Given** I search for an ambiguous city (e.g., "Portland")
   **When** I see the results
   **Then** both Portland, OR (UTC-8) and Portland, ME (UTC-5) are listed

---

## Requirements

### Functional Requirements

**FR-001**: Team Configuration
- MUST allow users to add up to 10 team members with name and timezone
- MUST persist team configuration in browser localStorage
- MUST support editing and deleting team members
- SHOULD validate timezone selections against IANA timezone database

**FR-002**: Timezone Visualization
- MUST display side-by-side view of next 7 days
- MUST show hours 0-23 for each team member's local time
- MUST highlight overlapping 9am-5pm work hours in green
- MUST update in real-time when team configuration changes
- SHOULD handle Daylight Saving Time transitions correctly

**FR-003**: Meeting Time Export
- MUST provide "Copy to Clipboard" functionality for formatted meeting times
- MUST show time in all team members' timezones in copied text
- MUST generate correct Google Calendar event creation URL
- SHOULD handle times spanning midnight with date notation

**FR-004**: User Interface
- MUST be responsive (desktop and mobile)
- MUST load initial view in < 2 seconds
- MUST support common browsers (Chrome, Firefox, Safari, Edge)
- SHOULD follow accessibility guidelines (WCAG 2.1 Level AA)

### Key Entities

**Team Member**
```typescript
interface TeamMember {
  id: string;              // UUID
  name: string;            // Display name (max 50 chars)
  timezone: string;        // IANA timezone (e.g., "America/Los_Angeles")
  createdAt: Date;
  updatedAt: Date;
}
```

**Team Configuration**
```typescript
interface TeamConfig {
  id: string;              // UUID
  members: TeamMember[];   // Max 10 members
  createdAt: Date;
  updatedAt: Date;
}
```

**Time Slot**
```typescript
interface TimeSlot {
  date: Date;              // ISO 8601
  hour: number;            // 0-23
  isOverlap: boolean;      // True if all members are in work hours
  memberTimes: {           // Map of member ID to local time
    [memberId: string]: {
      localHour: number;
      isWorkHours: boolean;  // 9am-5pm local time
    }
  }
}
```

### Non-Functional Requirements

**NFR-001**: Performance
- Page load < 2 seconds on 3G connection
- Timezone calculations complete in < 100ms for 10 members
- Smooth 60fps scrolling on mobile devices

**NFR-002**: Reliability
- 99% uptime for static hosting
- Graceful degradation if localStorage unavailable
- No data loss on browser refresh

**NFR-003**: Security
- No server-side data storage (privacy by design)
- No authentication required (reduces friction)
- No tracking or analytics without explicit consent

---

## Success Criteria

**SC-001**: Time Savings
- Users can find an overlapping meeting time in < 10 seconds (measured via user testing)
- 90% of users report time savings vs. worldtimebuddy.com

**SC-002**: Usability
- Users can complete first meeting search without documentation
- < 5% error rate in timezone selection

**SC-003**: Adoption
- 100 active users within first month (defined as 3+ visits)
- 50% weekly retention after 4 weeks

**SC-004**: Performance
- 95th percentile page load < 3 seconds
- Zero runtime errors in production (Sentry monitoring)

---

## Assumptions

1. **Timezone Data**: IANA timezone database is accurate and maintained by browser vendors
2. **Browser Support**: Modern browsers support localStorage (5MB minimum)
3. **Work Hours**: 9am-5pm is a reasonable default for "work hours" across cultures
4. **Team Size**: Most teams have 3-8 members, rarely exceeding 10
5. **Use Case**: Primary use is ad-hoc meeting scheduling, not recurring meetings
6. **Internet**: Users have reliable internet for initial app load (can work offline after)

---

## Dependencies

### External Dependencies
- **moment-timezone** (or date-fns-tz): Timezone calculations and DST handling
- **IANA Timezone Database**: Via browser or library
- **Browser localStorage API**: For data persistence
- **Clipboard API**: For copy functionality

### Optional Dependencies
- **Google Calendar API**: For calendar event creation (stretch goal)
- **Analytics**: PostHog or Plausible for usage tracking (if user consents)

---

## Out of Scope

### Not in MVP (P3 or Future)
- ❌ User authentication and multi-device sync
- ❌ Team collaboration features (sharing configurations)
- ❌ Calendar integration (reading existing availability)
- ❌ Recurring meeting optimization
- ❌ Holiday calendar awareness
- ❌ Automated meeting scheduling (AI suggestions)
- ❌ Email/Slack notifications
- ❌ Custom work hours per team member
- ❌ Multiple teams/workspaces
- ❌ Export to ICS file format

### Future Enhancements (Post-MVP)
- Google Calendar read integration to show actual availability
- Holiday awareness (public holidays by country)
- Custom work hours per person (not everyone is 9-5)
- Recurring meeting time finder
- Shareable team links

---

## Open Questions

1. **Work Hours Definition**: Should we allow users to customize 9am-5pm, or is this sufficient for MVP?
   - **Decision**: Start with fixed 9-5, add customization in P2

2. **Maximum Team Size**: Is 10 members sufficient, or do we need to support larger teams?
   - **Decision**: 10 is sufficient for 95% of use cases based on HN feedback

3. **Mobile vs Desktop**: Should we prioritize mobile or desktop experience?
   - **Decision**: Desktop first (most scheduling happens at desk), mobile P2

4. **Monetization**: Should MVP include payment or be free?
   - **Decision**: Free MVP to validate usage, add $10/month pricing after 100 users

---

## Risk Assessment

### High Risk
- **Daylight Saving Time bugs**: Complex edge cases when DST transitions differ by location
  - *Mitigation*: Use battle-tested library (moment-timezone), extensive testing

### Medium Risk
- **Browser compatibility**: localStorage limitations or clipboard API differences
  - *Mitigation*: Feature detection and graceful fallbacks

### Low Risk
- **User adoption**: Market validation is strong (25 HN mentions, clear pain point)
  - *Mitigation*: Already validated through HN research

---

## Definition of Done

A feature is considered **DONE** when:
- ✅ All P1 acceptance scenarios pass
- ✅ Code is reviewed and merged to main
- ✅ Deployed to production (Vercel/Netlify)
- ✅ Manual testing completed on Chrome, Firefox, Safari
- ✅ Mobile responsive testing completed
- ✅ No console errors or warnings
- ✅ Performance metrics meet SC-004
- ✅ User documentation updated (if needed)
