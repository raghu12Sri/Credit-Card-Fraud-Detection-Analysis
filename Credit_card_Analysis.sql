--                 Part I overall fraud analysis
--1. what is the overall fraud rate?
select 
	count(*) as total_transaction,
	count(*)filter (where classs = 1) as fraud_transactions,
	count(*) filter (where classs = 0 ) as legitimate_transactions,
	round(100.0 * count(*) filter(where classs = 1)/count(*), 4)as fraud_rate_percentage
from raw.credit_card_transcation;

-- 2. How do fradulent and legitimate transactions differ in value?
select 
	classs,
	count(*) as total_transactions,
	round(avg(amount), 2) as average_amount,
	round(sum(amount), 2) as total_amount,
	round(min(amount), 2) as minimum_amount,
	round(max(amount), 2) as maximum_amount
from raw.credit_card_transcation
group by classs
order by classs;

-- 3. how many transactions fall into each amount range?
select 
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transactions,
	count(*) filter (where classs = 1) as fraud_transactions,
	count(*) filter (where classs = 0) as legitimate_transactions
from raw.credit_card_transcation
group by 1
order by min(amount);

-- 4 which transaction amount rage has the highest fraud rate?
select 
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transactions,
	count(*) filter (where classs = 1) as fraud_transactions,
	round(
			100.0 * count(*) filter (where classs =1)/count(*), 4
	) as fraud_rate_percentage
from raw.credit_card_transcation
group by 1
order by fraud_rate_percentage desc;

--  				Part II - Time-based fraud analysis

--1. how does fraud activity changes across elapsed hour intervals?
select floor(time_seconds/3600)as elapsed_hour,
	count(*) as total_transactions,
	count(*) filter (where classs = 1) as fraud_transactions,
	round(
			100.0 * count(*) filter (where classs =1)/count(*), 4
	) as fraud_rate_percentage
from raw.credit_card_transcation
group by 1
order by 1;

--2. which combinations of elapsed hour and amount range have the highest fraud rates?
select floor (time_seconds/3600) as elapsed_hour,
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transactions,
	count(*) filter (where classs = 1) as fraud_transactions,
	round(
			100.0 * count(*) filter (where classs =1)/count(*), 4
	) as fraud_rate_percentage
from raw.credit_card_transcation
group by 1, 2
order by fraud_rate_percentage desc;

--3. which time and amount combinations have elevated fraud rates wth sufficient transcation volume?
with segment_analysis as(
	select 
		floor (time_seconds/3600) as elapsed_hour,
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transactions,
	count(*) filter (where classs = 1) as fraud_transactions,
	round(
			100.0 * count(*) filter (where classs =1)/count(*), 4
	) as fraud_rate_percentage
from raw.credit_card_transcation
group by 1, 2
)
select *,
round(100.0 * fraud_transactions/total_transactions,4) as fraud_rate_percentage,
rank() over(order by 1.0 * fraud_transactions / total_transactions desc) as risK_rank
from segment_analysis
where total_transactions >= 100
order by risk_rank;

-- 				III feature Analysis
--1. which of the 28 features have the largest average difference between fraud and legitimate transactions?
with feature_analysis as
(
	select 
		f.feature_name,
		avg(f.feature_value)filter (where t.classs =1) as fraud_average,
		avg(f.feature_value)filter (where t.classs =0 ) as legitimate_average
	from raw.credit_card_transcation as t
	cross join lateral
	(
values
	('v1', t.v1), ('v2', t.v2),
('v3', t.v3), ('v4', t.v4),
('v5', t.v5), ('v6', t.v6),
('v7', t.v7), ('v8', t.v8),
('v9', t.v9), ('v10', t.v10),
('v11', t.v11), ('v12', t.v12),
('v13', t.v13), ('v14', t.v14),
('v15', t.v15), ('v16', t.v16),
('v17', t.v17), ('v18', t.v18),
('v19', t.v19), ('v20', t.v20),
('v21', t.v21), ('v22', t.v22),
('v23', t.v23), ('v24', t.v24),
('v25', t.v25), ('v26', t.v26),
('v27', t.v27), ('v28', t.v28)
	) as f(feature_name, feature_value) 
	group by f.feature_name	
)
select feature_name,
	round(cast(fraud_average as numeric), 4)as fraud_average,
	round(cast(legitimate_average as numeric), 4) as legitimate_average,
	round(cast(abs(fraud_average - legitimate_average)as Numeric), 4) as average_difference,
	rank () over(order by abs(fraud_average- legitimate_average)desc)as feature_rank
	from feature_analysis
	order by feature_rank;


-- 2. which feature have the strongest correlation with fraud?
with feature_correlation as
	(
	select f.feature_name,
		corr(
			f.feature_value,
				cast(t.classs as double precision)) as fraud_correlation
		from raw.credit_card_transcation t
		cross join lateral
		(
values	
	('v1', t.v1), ('v2', t.v2),
('v3', t.v3), ('v4', t.v4),
('v5', t.v5), ('v6', t.v6),
('v7', t.v7), ('v8', t.v8),
('v9', t.v9), ('v10', t.v10),
('v11', t.v11), ('v12', t.v12),
('v13', t.v13), ('v14', t.v14),
('v15', t.v15), ('v16', t.v16),
('v17', t.v17), ('v18', t.v18),
('v19', t.v19), ('v20', t.v20),
('v21', t.v21), ('v22', t.v22),
('v23', t.v23), ('v24', t.v24),
('v25', t.v25), ('v26', t.v26),
('v27', t.v27), ('v28', t.v28)
		) as f(feature_name, feature_value)
		group by f.feature_name
		)
	select feature_name,
	round(cast(fraud_correlation as numeric), 4)as fraud_correlation,
	round(cast(abs(fraud_correlation)as numeric), 4)as correlation_strnegth,
	rank()over(order by abs(fraud_correlation)desc)as feature_rank
	from feature_correlation
	order by feature_rank;

--3. how do the top five correlated features diff between fraud and legitimate transactions?

select f.feature_name,
round(avg(f.feature_value) filter(where classs= 1 )::numeric, 4) as fraud_average,
round(avg(f.feature_value)filter (where classs =0 ):: numeric, 4)as legitimate_average,
round((avg(f.feature_value)filter(where classs = 1)
	-
		avg(f.feature_value)filter(where classs = 0)):: numeric, 4)as average_difference
from raw.credit_card_transcation t
cross join lateral
(values
	('v17', t.v17),
	('v14', t.v14),
	('v12', t.v12),
	('v10', t.v10),
	('v16', t.v16)
) as f(feature_name, feature_value)
group by f.feature_name
order by ABS(
avg(f.feature_value)filter(where t.classs = 1)-avg(f.feature_value)filter(where t.classs = 0)
)desc;


-- 					PART IV Financial Exposure and transaction investigation
-- 1. which amount ranges contribute the most to total fraudulent value?
select
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as fraud_transactions,
	round(sum(amount),2)as total_fraud_amount,
	round(avg(amount),2)as average_fraud_amount,
	round(100.0 * sum(amount)/ sum(sum(amount))over (), 2)as percentage_of_fraud_amount
	from raw.credit_card_transcation
	where classs= 1
	group by 1
	order by total_fraud_amount desc;

-- 2. what percentage of all fraudulent transcation fall into each amount range?
select
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as fraud_transaction,
	concat(round(100.0 * count(*)/ sum(count(*))over(),2),'%')as percentage_of_fraud_transaction
from raw.credit_card_transcation
where classs= 1
group by 1
order by fraud_transaction desc;

--3. what is the fraud rate across transcation amount ranges?
select
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transaction,
	count(*) filter (where classs =1 )as fraud_Transcations,
	round(100.0 * count(*) filter (where classs =1)/ count(*), 4)as fraud_percentage
from raw.credit_card_transcation
group by 1
order by fraud_percentage desc;


--4. what are the 20 higest-value fraudulent transactions?
select transcation_id,
time_seconds,
amount,
rank()over(order by amount desc) as amount_rank
from raw.credit_card_transcation
where classs =1 
order by amount desc
limit 20 

--5. which elapsed - hour interval have the highest fraud rates?
select 
	floor(time_seconds/3600)as elapsed_hour,
	count(*) as total_transactions,
	count(*) filter(where classs =1 ) as fraud_transactions,
	round(100.0 * count(*) filter (where classs =1 )/count(*), 4)as fraud_percentage,
	round(avg(amount), 2)as average_transaction_amount
from raw.credit_card_transcation
group by 1
order by fraud_percentage desc

--						V. Advance Risk and Data Quality Analysis

--1. Are fraudulent transactions usually large compared unusally large compared with legitimate transcation?
with legitimate_threshold as
	(
		select percentile_cont(0.99) within group (order by amount)as percentile_99
	from raw.credit_card_transcation
	where classs = 0 
	)
	select round(l.percentile_99:: numeric, 2)as legitimate_99th_percentile,
	count(*) as fraud_transactions_above_thresold,
	round(sum(t.amount),2)as total_fraud_amount_above_threshold,
	round(avg(t.amount),2)as average_fraud_amount_above_threshold
from raw.credit_card_transcation t
cross join legitimate_threshold l
where t.classs = 1
and t.amount > l.percentile_99
group by l.percentile_99;

--2. do the top five feature ghave different varibility between fraud and legitimate transactions?
select f.feature_name,
round(stddev_pop(f.feature_value)filter(where t.classs =1):: numeric, 4) as fraud_std_deviation,
round(stddev_pop(f.feature_value)filter(where t.classs = 0 ):: numeric, 4)as legitimate_std_deviation,
round(stddev_pop(f.feature_value)filter(where t.classs =1):: numeric, 4) as fraud_varibality
from raw.credit_card_transcation t
cross join lateral
(
values
	('v17', t.v17),
	('v14', t.v14),
	('v12', t.v12),
	('v10', t.v10),
	('v16', t.v16)
) as f(feature_name, feature_value)
group by f.feature_name
order by fraud_std_deviation desc;

-- 3. Does the final transaction table contain missing or invalid data?
select Count(*) as total_records,
count(*) filter (where transcation_id is null) as missing_id,
count(*) filter (where time_seconds is null) as missing_time,
count(*) filter (where amount is null )as missing_amount,
count(*) filter (where classs is null) as missing_class,
count(*) filter (where classs not in (0,1)) as invalid_class,
count(*) FILTER (WHERE amount< 0) as negative_amount,
count(*) filter (where time_seconds <0) as negative_time
from raw.credit_card_transcation;


--4. which elapsed- hour and amount segment have the highest fraud risk?
with overall as
(
	select 100.0* count(*) filter (where classs =1)/count(*) as overall_fraud_rate
	from raw.credit_card_transcation
),
segments as
(
	select floor (time_seconds/3600) as elapsed_hour,
	case
		when amount< 50 then 'below 50'
		when amount<100 then '50-99'
		when amount<500 then '100-499'
		when amount <1000 then '500-999'
		else '1000+'
	end as amount_range,
	count(*) as total_transactions,
	count(*) filter(where classs = 1 ) as fraud_transactions
	from raw.credit_card_transcation
	group by 1, 2
)
select 
	s.elapsed_hour,
	s.amount_range,
	s.total_transactions,
	s.fraud_transactions,
	round(100.0 * s.fraud_transactions/s.total_transactions, 4) as segment_fraud_rate,
	round(o.overall_fraud_rate:: numeric, 4) as overall_fraud_rate,
	round((100.0 * s.fraud_transactions/s.total_transactions):: numeric -
	o.overall_fraud_rate:: numeric, 4) as difference_from_overall

	from Segments s
	cross join overall o
	where s.total_transactions>= 100
	order by segment_fraud_rate desc;

--5. what are the final business-level fraud analytics KPIs
select count(*) as Total_transactions,
count(*) filter (where classs =1) as fraud_transactions,
count(*) filter (where classs = 0 ) as legitimate_transactions,
round(100.0 * count(*) filter (where classs =1)/count(*), 4) as fraud_rate_percentage,
round(sum(amount)filter (where classs =1), 2) as total_fraud_transaction_value,
round(avg(amount)filter (where classs =1), 2) as average_fraud_transaction_value,
round(sum(amount)filter (where classs = 0), 2)as total_legitimate_transaction_value,
round(avg(amount)filter(where classs = 0), 2 ) as average_legitimate_transaction_value,
round(max(amount) filter (where classs = 1), 2) ashighest_fraud_transaction_value
from raw.credit_card_transcation;


select * from raw.credit_card_transcation