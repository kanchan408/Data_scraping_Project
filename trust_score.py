def calculate_trust_score(author, citation, domain, recency, disclaimer):

    score = (
        0.25 * author +
        0.20 * citation +
        0.20 * domain +
        0.20 * recency +
        0.15 * disclaimer
    )

    return round(score,2)