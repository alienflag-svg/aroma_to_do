# Путь к Python в venv
from bottle import Bottle, run, request, template, redirect, response, static_file, SimpleTemplate, HTTPError
import bcrypt
import sqlite3
from datetime import date
from datetime import datetime
import config
import secrets
from functools import wraps

# Вложенное приложение
app = Bottle()

# Корневое приложение
root = Bottle()
SimpleTemplate.defaults["get_url"] = app.get_url

# if config.mount_path and config.mount_path != '/':
#      # Если указан конкретный префикс, монтируем
#     root.mount(config.mount_path, app)
# else:
#     # Если путь корневой, объединяем маршруты app в root
#     print('объединение')
#     root.merge(app)







DATABASE = config.db_path
ON_PAGE = config.on_page
TEMPLATE = """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" 
  "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta charset="UTF-8">
<title>RoM</title>
</head>
<body>
{{body}}
</body>
</html>"""

# --- DB connection helper ---
def get_db():
    return sqlite3.connect(DATABASE)
    
# --- Session helpers ---
def get_current_user():
   
    return request.get_cookie('user', secret=config.secret)
    
def get_current_base():
   
    base = request.get_cookie('base', secret=config.secret)
    if not base:
        base = 'main'
        response.set_cookie('base', base, secret=config.secret, path=app.get_url('/'))     
    return base   

def get_csrf_token():
    token = request.get_cookie('csrf', secret=config.secret)
    if not token:
        token = secrets.token_hex(16)
        response.set_cookie('csrf', token, secret=config.secret, path=app.get_url('/'))
    return token

# --- Global hooks ---
@app.hook('before_request')
def check_auth_and_csrf():
   
    path = request.path
    public_paths = ['/login', '/logout']
    
    # Auth check
    if not any(path.startswith(p) for p in public_paths):
        if not get_current_user():
            redirect(app.get_url('/login'))

    # CSRF check for POST
    if request.method == 'POST':
        token_from_cookie = request.get_cookie('csrf', secret=config.secret)
        token_from_form = request.forms.get('_csrf')
        if not token_from_cookie or not token_from_form or token_from_cookie != token_from_form:
            raise HTTPError(403, "CSRF token mismatch") 
    

@app.hook('after_request')
def set_charset():
    
    response.headers['Content-Type'] = 'text/html; charset=UTF-8'

def filter(status):
    match status:
        case '0':
            return 'waiting'
        case '1':
            return 'completed'
        case '2':
            return 'canceled'
        case '3':
            return 'failed'
        case _:
            return '...'


@app.route('/',name='main')
def show_records():
   
    #авторизация, токен
    user = get_current_user()
    base = get_current_base()
    csrf_token = get_csrf_token()
    #логика
    status = request.query.get('status')
    status_q = ""
    page = request.query.get('page')
    page_q = ""
    fort = ON_PAGE
    back = 0
    go = request.query.get('go')
    go_q = ''
    term = request.query.get('term')
    delayed = False
    f_from = ""
    f_now = ""
    f_status = ""
    f_term = ""

    if go=='now':
        go_q = f' AND `date`>=date()'
        f_now = "only upcoming"
    else:
        go = ''
    
    if status is not None and status!='':
        status_q=f'AND status={status}'
        f_status=""+filter(status)
    else:
        status=''

    if term=='delayed':
        delayed = True
        f_status="delayed"
        
            
    if page is not None and page!="0" and page!='':
        page_q=f' OFFSET {page}'
        fort = int(page) + ON_PAGE
        back = int(page) - ON_PAGE
        f_from = f" from {page}"
    else:
        page=''

    if delayed:
        q = f'SELECT * FROM todo WHERE base="{base}" AND user="{user}" AND status=0 AND date<date() ORDER BY date DESC LIMIT {ON_PAGE} {page_q}'    
    else:
        q = f'SELECT * FROM todo WHERE base="{base}" AND user="{user}" AND 1 {status_q} {go_q} ORDER BY date DESC LIMIT {ON_PAGE} {page_q}'
        
    
    

    #get all records
    conn = get_db()
    c = conn.cursor()
    c.execute(q)
    records = c.fetchall()
    conn.close()
    
    q_bases = f'SELECT name FROM bases'
    
    #get all records
    conn = get_db()
    c = conn.cursor()
    c.execute(q_bases)
    bases = c.fetchall()
    conn.close() 

    changebase = template('bases',bases=bases,base=base)
    

    view = {}
    
    view['h'] = f'Now viewing {f_now} {f_status} records {f_from} '
    view['title']='ARoMa: '+view['h']
    view['records']=records
    view['fort'] = fort
    view['back'] = back
    view['page'] = page
    view['status'] = status
    view['go'] = go
    view['now']=date.today()
    view['user']=user
    view['base']=base
    view['changebase'] = changebase
    view['csrf_token']=csrf_token
    view['datetime']=datetime.now()
    #for record in records:
        
        #body += f"<p> {record[1]}: {record[2]} "\
                #f"<br><a href='/{record[0]}/update/complete'>complete</a>,"\
               # f"<a href='/{record[0]}/update/cancel'>cancel</a>,"\
               # f"<a href='/{record[0]}/update/fail'>fail</a>)</p>"

    return template('rom',view)
    
#auth routes    
@app.route('/login')
def login_form():
    
    csrf_token = get_csrf_token()
    if config.single_mode:
        login = config.default_user
        response.set_cookie('user', login, secret=config.secret, path=app.get_url('/'))
        redirect(app.get_url('main'))
        
    return template('login', error=None, csrf_token=csrf_token)

@app.post('/login')
def login_submit():
    login = request.forms.get('login')
    password = request.forms.get('password')
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT password_hash FROM users WHERE login = ?", (login,))
    row = cur.fetchone()
    if row and bcrypt.checkpw(password.encode(), row[0].encode()):
        response.set_cookie('user', login, secret=config.secret, path=app.get_url('/'))
        redirect(app.get_url('main'))
    else:
        return template('login', error="Неверный логин или пароль", csrf_token=get_csrf_token())

@app.route('/logout')
def logout():
    
    response.delete_cookie('user', path=app.get_url('/'))
    response.delete_cookie('csrf', path=app.get_url('/'))
    redirect(app.get_url('/login'))

#logic routes
@app.route('/create')
def create():
    #авторизация, токен
    user = get_current_user()
    csrf_token = get_csrf_token()
    
    current_date = date.today()
    
    view = {}
    view['action'] = app.get_url('/store')
    view['value'] = current_date
    view['textarea'] = ''
    view['user']=user
    view['csrf_token']=csrf_token
    
    #view['body'] = f'<form action="'+app.get_url('/store')+'" method="POST" accept-charset="UTF-8"> '\
    #f'<br><input type="date" name="date" value="{current_date}">'\
    #f'<br><textarea name="content" rows="3" cols="30" placeholder="Следующий шаг"></textarea>'\
    #f'<br><input type="submit" value="make">'\
    #f'</form>' \
    #f'<br><a href="'+app.get_url('main')+'">Вернуться</a>'

    #return TEMPLATE.replace('{{body}}',body)
    return template('action',view)

@app.route('/<id>/edit', name='edit')
def edit(id):
    #авторизация, токен
    user = get_current_user()
    csrf_token = get_csrf_token()
    
    q = f'select * from todo where id={id} AND user="{user}"'    
    conn = get_db()
    c = conn.cursor()
    c.execute(q)
    records = c.fetchall()
    conn.close()
    view = {}
    for record in records:
        view['action'] = app.get_url('post_update',id=id)
        view['value'] = record[1]
        view['textarea'] = record[2]
        view['user']=user
        view['csrf_token']=csrf_token
        #view['body'] = f'<form action="'+app.get_url('post_update',id=id)+'" method="POST" accept-charset="UTF-8"> '\
        #f'<br><input type="date" name="date" value="{record[1]}">'\
        #f'<br><textarea name="content" rows="3" cols="30" placeholder="Следующий шаг">{record[2]}</textarea>'\
        #f'<br><input type="submit" value="change">'\
        #f'</form>' \
        #f'<br><a href="'+app.get_url('main')+'">Вернуться</a>'

    #return TEMPLATE.replace('{{body}}',body)
    return template('action',view)
    
@app.route('/changebase', name='changebase')
def changebase():
    basename = request.query.get('basename')
    response.set_cookie('base', basename, secret=config.secret, path=app.get_url('/'))
    #return template('empty',basename=basename)
    return redirect(app.get_url('main'))

    

@app.post('/store')
def store():
    user = get_current_user()
    base = get_current_base()
    conn = get_db()
    c = conn.cursor()
    date = request.forms.get('date')
    content = request.forms.get('content').encode('latin1').decode('utf-8')
    store=f'insert into `todo` (`date`,`content`,`user`,`base`) VALUES("{date}","{content}","{user}","{base}")'
    c.execute(store)
    conn.commit()
    conn.close()
    return redirect(app.get_url('main'))

@app.post('/<id>/update', name='post_update')
def upd(id):
    user = get_current_user()
    conn = get_db()
    c = conn.cursor()
    date = request.forms.get('date')
    content = request.forms.get('content').encode('latin1').decode('utf-8')
    store=f'update `todo` set `date`="{date}",`content`="{content}" where id="{id}" AND user="{user}"'
    c.execute(store)
    conn.commit()
    conn.close()
   
    return redirect(app.get_url('main'))
    
    
    
    
@app.post('/status', name='status')
def update():
    user = get_current_user()
    conn = get_db()
    c = conn.cursor()
    q = ''
    id = request.forms.get('id')
    action = request.forms.get('action')
    match action:
        case 'delete':
           q =f'delete from todo where id={id}'
        case 'complete':
           q =f'update todo set status=1 where id={id}'
        case 'cancel':
           q =f'update todo set status=2 where id={id}'
        case 'fail':
           q =f'update todo set status=3 where id={id}'
    
    q = f'{q} AND user="{user}"'
    c.execute(q)
    conn.commit()
    conn.close()            
    return redirect(app.get_url('main'))   


if config.mount_path and config.mount_path != '/':
     # Если указан конкретный префикс, монтируем
    root.mount(config.mount_path, app)
else:
    # Если путь корневой, объединяем маршруты app в root
    
    root.merge(app)



#if __name__ == "__main__":
#    app.run(host='localhost', port=8080, debug=True)

if __name__ == "__main__":
    run(app=root, host=config.host, port=config.port, debug=False)
