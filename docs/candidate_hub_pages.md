# Candidate hub pages

Pages in `parsed_content` that look like navigation hubs rather than
prose articles: they contain NHS card-group / key-links navigation
components AND have zero substantive paragraphs (>= 20 words).

Detection: `<main id=maincontent>` has an element whose class matches
`card-group__item` or `hub-key-links__list-item`, and no paragraph with
>= 20 words. NOT removed - listed only for review.

Count: 12 of 340 parsed articles.

- https://www.nhs.uk/baby/babys-development/  (nav_cards=4)
- https://www.nhs.uk/baby/babys-development/behaviour/  (nav_cards=3)
- https://www.nhs.uk/baby/babys-development/height-weight-and-reviews/  (nav_cards=2)
- https://www.nhs.uk/baby/babys-development/play-and-learning/  (nav_cards=4)
- https://www.nhs.uk/baby/babys-development/teething/  (nav_cards=3)
- https://www.nhs.uk/baby/breastfeeding-and-bottle-feeding/  (nav_cards=4)
- https://www.nhs.uk/baby/breastfeeding-and-bottle-feeding/breastfeeding-problems/  (nav_cards=4)
- https://www.nhs.uk/baby/first-aid-and-safety/  (nav_cards=2)
- https://www.nhs.uk/baby/first-aid-and-safety/first-aid/  (nav_cards=3)
- https://www.nhs.uk/baby/first-aid-and-safety/safety/  (nav_cards=3)
- https://www.nhs.uk/baby/newborn-screening/  (nav_cards=3)
- https://www.nhs.uk/baby/newborn-twins-and-multiples/  (nav_cards=4)
