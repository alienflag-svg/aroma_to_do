### Aroma To-Do
A small To-Do list app written in Python using Bottle.py framework. Starts as HTTP server. SQLite is used for storing data.
Files:
- ```app.py```  - main script
- ```config.py``` - settings (path to db, IP and port listened, etc)
- ```init.py``` - initializes the selected database (db path specified in config.py)
- ```init.sql``` - SQL for manual database initialization
- ```views\*.tpl``` - HTML page templates
- SQLite database file is created at  path specified in settings when app is started for the first time, if it doesn't exist. Before use, the database must be initialized (see).

Dependencies:
```
pip install bottle bcrypt
```
Prepare:
- Set up ```config.py```: path to database (will be created if don't exist), IP and port, root path for your app ('/' by default)
- Run ```python init.py``` or initialize db manually

Run:
- Run ```python app.py```
- Navigate to the specified address and port and root path in your browser. For example ```http://127.0.0.1:8080/app```


