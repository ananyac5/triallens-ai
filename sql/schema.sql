CREATE TABLE IF NOT EXISTS trials (
    nct_id VARCHAR(20) PRIMARY KEY,
    title TEXT,
    status VARCHAR(50) NOT NULL,
    why_stopped TEXT,
    start_date TEXT,
    completion_date TEXT,
    last_updated DATE,
    first_posted DATE,
    sponsor TEXT,
    study_type VARCHAR(50),
    enrollment BIGINT,
    enrollment_type VARCHAR(20),
    minimum_age VARCHAR(50),
    maximum_age VARCHAR(50),
    sex VARCHAR(20),
    eligibility_criteria TEXT
);

CREATE TABLE IF NOT EXISTS conditions (
    condition_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    condition_name TEXT UNIQUE NOT NULL
);


CREATE TABLE IF NOT EXISTS trial_conditions (
    nct_id VARCHAR(20) REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    condition_id BIGINT REFERENCES conditions(condition_id)
        ON DELETE CASCADE,
    PRIMARY KEY (nct_id, condition_id)
);


CREATE TABLE IF NOT EXISTS locations (
    location_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nct_id VARCHAR(20) NOT NULL REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    facility TEXT,
    city TEXT,
    state TEXT,
    country TEXT,
    postal_code TEXT,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION
);


CREATE TABLE IF NOT EXISTS interventions (
    intervention_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nct_id VARCHAR(20) NOT NULL REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    intervention_type TEXT,
    intervention_name TEXT,
    description TEXT
);


CREATE TABLE IF NOT EXISTS integrity_findings (
    finding_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nct_id VARCHAR(20) NOT NULL REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    rule_id VARCHAR(10) NOT NULL,
    category TEXT,
    field TEXT,
    severity TEXT,
    description TEXT
);

CREATE TABLE IF NOT EXISTS trial_phases (
    nct_id VARCHAR(20) REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    phase VARCHAR(30),
    PRIMARY KEY (nct_id, phase)
);


CREATE TABLE IF NOT EXISTS trial_search_conditions (
    nct_id VARCHAR(20) REFERENCES trials(nct_id)
        ON DELETE CASCADE,
    search_condition TEXT,
    PRIMARY KEY (nct_id, search_condition)
);

ALTER TABLE trials
ADD COLUMN IF NOT EXISTS start_date_type VARCHAR(20);

ALTER TABLE trials
ADD COLUMN IF NOT EXISTS completion_date_type VARCHAR(20);


CREATE INDEX IF NOT EXISTS idx_trials_status
ON trials(status);

CREATE INDEX IF NOT EXISTS idx_trials_study_type
ON trials(study_type);

CREATE INDEX IF NOT EXISTS idx_locations_nct_id
ON locations(nct_id);

CREATE INDEX IF NOT EXISTS idx_locations_country
ON locations(country);

CREATE INDEX IF NOT EXISTS idx_interventions_nct_id
ON interventions(nct_id);

CREATE INDEX IF NOT EXISTS idx_findings_nct_id
ON integrity_findings(nct_id);

CREATE INDEX IF NOT EXISTS idx_findings_rule_id
ON integrity_findings(rule_id);

CREATE INDEX IF NOT EXISTS idx_trial_conditions_condition
ON trial_conditions(condition_id);