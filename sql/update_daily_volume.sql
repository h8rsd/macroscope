INSERT INTO daily_volume (currency_id, volume_date, total_volume)
SELECT
    currency_id,
    DATE(volume_datetime),
    volume
FROM market_volume mv
WHERE volume_datetime = (
    SELECT MAX(volume_datetime)
    FROM market_volume
    WHERE currency_id = mv.currency_id
      AND DATE(volume_datetime) = DATE(mv.volume_datetime)
)
ON CONFLICT(currency_id, volume_date)
DO UPDATE SET total_volume = excluded.total_volume;
