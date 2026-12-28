-- TrialLens AI
-- Clinical Trial Data Intelligence Queries


-- 1. Trial distribution by recruitment status

SELECT
    status,
    COUNT(*) AS trial_count,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM trials
GROUP BY status
ORDER BY trial_count DESC;


-- 2. Trial distribution by study type

SELECT
    study_type,
    COUNT(*) AS trial_count
FROM trials
GROUP BY study_type
ORDER BY trial_count DESC;


-- 3. Data integrity findings by validation rule

SELECT
    rule_id,
    category,
    COUNT(*) AS issue_count
FROM integrity_findings
GROUP BY rule_id, category
ORDER BY issue_count DESC;


-- 4. Integrity flag rates by search condition

SELECT
    sc.search_condition,
    COUNT(DISTINCT sc.nct_id) AS total_trials,
    COUNT(DISTINCT f.nct_id) AS flagged_trials,
    ROUND(
        100.0 * COUNT(DISTINCT f.nct_id) /
        NULLIF(COUNT(DISTINCT sc.nct_id), 0),
        2
    ) AS flagged_percentage
FROM trial_search_conditions sc
LEFT JOIN integrity_findings f
    ON sc.nct_id = f.nct_id
GROUP BY sc.search_condition
ORDER BY flagged_percentage DESC;


-- 5. Geographic distribution of clinical trials

SELECT
    country,
    COUNT(*) AS listed_locations,
    COUNT(DISTINCT nct_id) AS unique_trials
FROM locations
WHERE country IS NOT NULL
GROUP BY country
ORDER BY unique_trials DESC
LIMIT 15;


-- 6. Enrollment statistics by study type
-- Restrict analysis to reported actual enrollment

SELECT
    study_type,
    COUNT(*) AS trials_with_actual_enrollment,
    ROUND(AVG(enrollment), 2) AS mean_enrollment,
    PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY enrollment
        ) AS median_enrollment,
    MIN(enrollment) AS minimum_enrollment,
    MAX(enrollment) AS maximum_enrollment
FROM trials
WHERE enrollment IS NOT NULL
    AND enrollment_type = 'ACTUAL'
    AND enrollment >= 0
GROUP BY study_type
ORDER BY trials_with_actual_enrollment DESC;


-- 7. Missing stopping reasons among applicable trials

SELECT
    COUNT(*) AS stopped_trials,
    COUNT(*) FILTER (
        WHERE why_stopped IS NULL
        OR BTRIM(why_stopped) = ''
    ) AS missing_reasons,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE why_stopped IS NULL
            OR BTRIM(why_stopped) = ''
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS missing_reason_percentage
FROM trials
WHERE status IN (
    'TERMINATED',
    'WITHDRAWN',
    'SUSPENDED'
);


-- 8. Most frequently recorded medical conditions

SELECT
    c.condition_name,
    COUNT(DISTINCT tc.nct_id) AS trial_count
FROM conditions c
JOIN trial_conditions tc
    ON c.condition_id = tc.condition_id
GROUP BY c.condition_name
ORDER BY trial_count DESC
LIMIT 15;


-- 9. Intervention distribution

SELECT
    intervention_type,
    COUNT(*) AS intervention_count,
    COUNT(DISTINCT nct_id) AS unique_trials
FROM interventions
GROUP BY intervention_type
ORDER BY intervention_count DESC;


-- 10. Recruiting trials without listed locations

SELECT
    t.nct_id,
    t.title,
    t.sponsor
FROM trials t
LEFT JOIN locations l
    ON t.nct_id = l.nct_id
WHERE t.status = 'RECRUITING'
    AND l.location_id IS NULL;


-- 11. Detailed data integrity findings

SELECT
    t.nct_id,
    t.title,
    t.status,
    t.study_type,
    f.rule_id,
    f.category,
    f.description
FROM trials t
JOIN integrity_findings f
    ON t.nct_id = f.nct_id
ORDER BY f.rule_id, t.nct_id
LIMIT 20;


-- 12. Clinical trials appearing in multiple searches

SELECT
    nct_id,
    COUNT(*) AS search_count,
    STRING_AGG(
        search_condition,
        ', ' ORDER BY search_condition
    ) AS matched_searches
FROM trial_search_conditions
GROUP BY nct_id
HAVING COUNT(*) > 1
ORDER BY search_count DESC;