-- Create reports_report if not exists and insert 10 rows as fallback for initial verification
CREATE TABLE IF NOT EXISTS reports_report (
  id serial PRIMARY KEY,
  title text,
  content text,
  created_at timestamp without time zone DEFAULT now()
);

DO $$
BEGIN
  IF (SELECT count(*) FROM reports_report) < 10 THEN
    INSERT INTO reports_report (title, content)
    SELECT 'Report ' || g, 'Sample content ' || g FROM generate_series(1,10) AS g;
  END IF;
END$$;
