# Why Distance Slows Down the Internet

**General purpose:** To inform
**Specific purpose:** To inform my classmates about how edge computing makes websites faster
**Thesis:** Edge computing speeds up the web by moving work closer to the people using it.

## I. Introduction

- A. **Hook:** Your click can travel halfway around the world before a page loads.
- B. **Relevance:** Everyone here uses websites, and most of us want to build them.
- C. **Credibility:** I'm a software engineering fellow who studies cloud infrastructure.
- D. **Thesis:** Edge computing speeds up the web by moving work closer to the people using it.
- E. **Preview:** I'll cover why distance matters, how the edge helps, and where it falls short.

**Transition:** Let's start with the problem, which is physics.

## II. Body

### Main point 1: Distance adds delay that faster servers can't remove

- A. Data has a speed limit.
  - 1. Light in fiber covers about 200 km per millisecond. [cite source]
  - 1. New York to Singapore is about 15,300 km, so a round trip takes at least 150 ms.
- B. Delays stack up.
  - 1. Loading one page often takes several round trips. [cite source]

**Transition:** We can't speed up light, but we can shorten the trip.

### Main point 2: Edge computing shortens the trip

- A. Copies of files are stored near users.
  - 1. A content delivery network saves images and pages in many cities. [cite source]
- B. Code can run nearby too.
  - 1. Example: a login check can run in a nearby city instead of a distant data center.

**Transition:** That sounds perfect, but there are trade-offs.

### Main point 3: The edge isn't right for everything

- A. Shared data is hard to keep in sync.
  - 1. Example: two people buy the last concert ticket from different cities.
- B. Edge code often has tighter limits.
  - 1. Many platforms cap memory and running time. [cite source]

**Transition:** So what should you remember?

## III. Conclusion

- A. **Restate thesis:** The closer the work is to the user, the faster the web feels.
- B. **Recap:** Distance causes delay, the edge shortens it, and shared data is the trade-off.
- C. **Closing line:** Next time a page loads instantly, your click may never have left town.

## References

- [Source for fiber speed]
- [Source for round trips per page]
- [Source for content delivery networks]
- [Source for edge platform limits]
