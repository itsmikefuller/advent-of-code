DROP TABLE
workingDepth
,workingDepth2
,workingDepth3
,workingDepth4
;

CREATE TABLE workingDepth (
    depthNumber int IDENTITY(1,1) PRIMARY KEY,
    depth INT
  );
  
INSERT INTO workingDepth
SELECT * FROM input_day1;

SELECT 
[a].*
,[b].depth as previousDepth
,CASE 
	WHEN [a].depth > [b].[depth]
    	THEN 1
 	ELSE 0
 END								AS [increase]
into workingDepth2
FROM workingDepth as [a]
LEFT JOIN workingDepth as [b]
on [a].depthNumber = [b].depthNumber + 1;

--select SUM(increase)
--from workingDepth2;
/* Answer: 1752 */

SELECT 
[a].depthNumber
,[a].depth
,[a].previousDepth
,[b].depth as previousPreviousDepth
,[a].depth + [a].previousDepth + [b].depth AS [sum]
into workingDepth3
FROM workingDepth2 as [a]
LEFT JOIN workingDepth2 as [b]
on [a].depthNumber = [b].depthNumber + 2;

SELECT 
[a].[sum]
,[b].[sum] as previousSum
,CASE 
	WHEN [a].sum > [b].[sum]
    	THEN 1
 	ELSE 0
 END								AS [increase]
into workingDepth4
FROM workingDepth3 as [a]
left join workingDepth3 as [b]
on [a].depthNumber = [b].depthNumber + 1;
;

select SUM(increase)
from workingDepth4;
/* Answer: 1781 */