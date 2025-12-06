DROP TABLE workingDepth, workingDepth2;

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
 END								AS [Increase]
into workingDepth2
FROM workingDepth as [a]
LEFT JOIN workingDepth as [b]
on [a].depthNumber = [b].depthNumber + 1;

select SUM(Increase)
from workingDepth2

/* Answer: 1752 */