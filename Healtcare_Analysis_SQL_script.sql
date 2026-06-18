Create Database Healthcare_Analysis;
Use Healthcare_Analysis;
select * from healthcare;

-- 1. Most Common Medical Conditions
SELECT `Medical Condition`,
COUNT(*) AS total_patients
FROM healthcare
GROUP BY `Medical Condition`
ORDER BY total_patients DESC;


-- 2. Highest Billing Hospitals
SELECT hospital,
SUM(`Billing Amount`) AS total_billing
FROM healthcare
GROUP BY hospital
ORDER BY total_billing DESC;


-- 3. Average Length of Stay
SELECT
AVG(DATEDIFF(`Discharge Date`, `Date of Admission`))
AS avg_stay
FROM healthcare;


-- 4. Patients by Gender
SELECT gender,
COUNT(*) AS total_patients
FROM healthcare
GROUP BY gender;


-- 5. Top Insurance Providers
SELECT `Insurance Provider`,
COUNT(*) AS patients
FROM healthcare
GROUP BY `Insurance Provider`
ORDER BY patients DESC;


-- 6. Average Billing by Medical Condition
SELECT `Medical Condition`,
AVG(`Billing Amount`) AS avg_bill
FROM healthcare
GROUP BY `Medical Condition`
ORDER BY avg_bill DESC;


-- 7. Readmission Analysis
SELECT ï»¿Name,
COUNT(*) AS admissions
FROM healthcare
GROUP BY ï»¿Name
HAVING COUNT(*) > 1;


-- 8. Monthly Admissions Trend
SELECT
YEAR(`Date of Admission`) AS year,
MONTH(`Date of Admission`) AS month,
COUNT(*) AS admissions
FROM healthcare
GROUP BY year, month;

