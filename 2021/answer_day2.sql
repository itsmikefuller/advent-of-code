drop table working;

create table working(ForwardAmount int,DownAmount int,UpAmount int);

insert into Working
SELECT
cast(replace(c1,'forward ','') as int)
,0
,0
from input_day2
where c1 like 'forward%'

insert into working
SELECT
0
,cast(replace(c1,'down ','') as int)
,0
from input_day2
where c1 like 'down%'

insert into working
SELECT
0
,0
,cast(replace(c1,'up ','') as int)
from input_day2
where c1 like 'up%'

select sum(forwardamount) * (sum(downamount)-sum(upamount)) from working