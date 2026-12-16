# Learning and Gamification Specification

## Learning loop
Discover → understand → distinguish → retrieve → receive feedback → schedule review → apply → reassess.

## Spaced repetition
Use a well-maintained FSRS implementation after API and license review. The scheduler operates on user-local review state, not canonical concept records. Preserve historical scheduling data during algorithm upgrades.

## Card types
- Definition recall
- Contrast/discrimination
- Relation direction
- Example classification
- Sequence reconstruction
- Graph path reasoning
- Applied scenario

## Gamification
Reward evidence of learning, not raw clicks:
- consistency: completed scheduled reviews
- retention: delayed correct retrieval
- discrimination: correctly distinguishing similar concepts
- graph literacy: correctly identifying relation type and direction
- application: using a concept in a new context

## Avoid
- streak pressure that punishes breaks
- leaderboards as default
- points for opening screens
- inflated mastery percentages
- random rewards unrelated to learning

## Mastery
Mastery is a provisional estimate based on repeated retrieval across time and contexts. Always expose sample size, recency and uncertainty.
