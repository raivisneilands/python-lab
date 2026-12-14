BEGIN;

-- This is how all the tables inside the advanced_ai_qualification_system database gets created.
-- This should be ran after the database is created. Check the README.md file on how to create the database.

-- Table: public.leads

CREATE TABLE IF NOT EXISTS public.leads
(
    id_lead text NOT NULL,
    customer character varying(255) NOT NULL,
    company character varying(255) NOT NULL,
    service character varying(255) NOT NULL,
    message text NOT NULL,
    budget integer,
    timeline text,
    current_process text,
    email character varying(255) NOT NULL,
    status character varying(255) NOT NULL DEFAULT 'received' ,
    created_at timestamp with time zone NOT NULL DEFAULT now(),
    content_hash text NOT NULL,
    CONSTRAINT leads_pkey PRIMARY KEY (id_lead),
    CONSTRAINT leads_content_hash_key UNIQUE (content_hash),
    CONSTRAINT chk_positive_budget CHECK (budget >= 0),
    CONSTRAINT chk_lead_status CHECK (status in ('received', 'analyzed', 'analysis_failed', 'awaiting_review', 'booked', 'denied', 'notified', 'notification_pending'))
);

-- Table: public.ai_responses

CREATE TABLE IF NOT EXISTS public.ai_responses
(
    id_response character varying(255) NOT NULL,
    lead_summary text NOT NULL,
    identified_problem text NOT NULL,
    customer_selected_service character varying(255) NOT NULL,
    recommended_service character varying(255) NOT NULL,
    reason text,
    service_fit character varying(255) NOT NULL,
    qualification_score integer NOT NULL,
    qualification character varying(255) NOT NULL,
    missing_information text[],
    follow_up_questions text[],
    suggested_next_steps text[],
    lead_id text NOT NULL,
    model character varying(255),
    prompt_version character varying(50),
    input_tokens integer,
    output_tokens integer,
    created_at timestamp with time zone NOT NULL DEFAULT now(),
    CONSTRAINT ai_responses_pkey PRIMARY KEY (id_response),
    CONSTRAINT ai_responses_lead_id_key UNIQUE (lead_id),
    CONSTRAINT ai_responses_lead_id_fkey FOREIGN KEY (lead_id)
        REFERENCES public.leads (id_lead)
        ON DELETE CASCADE,
    CONSTRAINT ai_responses_qualification_check CHECK (qualification in ('qualified', 'not_qualified', 'needs_review')),
    CONSTRAINT ai_responses_qualification_score_check CHECK (qualification_score >= 0 AND qualification_score <= 100),
    CONSTRAINT ai_responses_service_fit_check CHECK (service_fit in ('good_fit', 'poor_fit', 'uncertain'))
);

-- Table: public.appointments

CREATE TABLE IF NOT EXISTS public.appointments
(
    id_appointment character varying(255) NOT NULL,
    lead_id text NOT NULL,
    datetime timestamp with time zone NOT NULL,
    created_at timestamp with time zone NOT NULL DEFAULT now(),
    CONSTRAINT appointments_pkey PRIMARY KEY (id_appointment),
    CONSTRAINT appointments_datetime_key UNIQUE (datetime),
    CONSTRAINT appointments_lead_id_key UNIQUE (lead_id),
    CONSTRAINT appointments_lead_id_fkey FOREIGN KEY (lead_id)
        REFERENCES public.leads (id_lead)
        ON DELETE CASCADE
);

-- Table: public.notifications

CREATE TABLE IF NOT EXISTS public.notifications
(
    id_notification serial NOT NULL,
    notification_type character varying(255) NOT NULL,
    recipient character varying(255) NOT NULL,
    status character varying(255) NOT NULL DEFAULT 'pending',
    message text,
    lead_id text NOT NULL,
    created_at timestamp with time zone NOT NULL DEFAULT now(),
    sent_at timestamp with time zone,
    CONSTRAINT notifications_pkey PRIMARY KEY (id_notification),
    CONSTRAINT notifications_lead_id_fkey FOREIGN KEY (lead_id)
        REFERENCES public.leads (id_lead)
        ON DELETE CASCADE,
    CONSTRAINT chk_notification_status CHECK (status in ('pending', 'sent', 'failed_to_send'))
);

-- Table: public.lead_reviews

CREATE TABLE IF NOT EXISTS public.lead_reviews
(
    id_review character varying(255) NOT NULL,
    lead_id text NOT NULL,
    reviewer character varying(255) NOT NULL,
    decision character varying(255) NOT NULL,
    comments text,
    reviewed_at timestamp with time zone NOT NULL DEFAULT now(),
    CONSTRAINT lead_reviews_pkey PRIMARY KEY (id_review),
    CONSTRAINT lead_reviews_lead_id_fkey FOREIGN KEY (lead_id)
        REFERENCES public.leads (id_lead)
        ON DELETE CASCADE,
    CONSTRAINT chk_decision CHECK (decision in ('confirmed', 'denied'))
);

COMMIT;