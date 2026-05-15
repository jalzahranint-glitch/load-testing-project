{\rtf1\ansi\ansicpg1252\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset178 GeezaPro;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww28600\viewh18000\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Performance Testing Using Locust\
\
## Overview\
This project evaluates system performance under different load conditions using the Locust framework.\
\
The system was tested under light, medium, heavy, and spike load scenarios to analyze response time, throughput, and failures.\
\
## Technologies Used\
- Python\
- Locust\
- REST API Testing\
\
## Test Scenarios\
| Scenario | Users |\
|---|---|\
| Light Load | 100 |\
| Medium Load | 1000 |\
| Heavy Load | 10000 |\
| Spike Test | 4000 |\
\
## Key Findings\
- Stable performance under low load\
- Increased response time under medium and heavy load\
- API bottleneck detected during stress testing\
- Spike testing revealed scalability limitations\
\
## Files Included\
- `locustfile.py`\
- `load_test_tasks.py`\
- `report.pdf`\
- `log.txt`\
- `test_file.txt`\
\
## Results\
The system handled low traffic efficiently, but performance degraded significantly under heavy concurrent load. The external API became the primary bottleneck during stress testing.\
\
## Future Improvements\
- Add caching\
- Use asynchronous requests\
- Improve API scalability\
- Implement distributed load testing}