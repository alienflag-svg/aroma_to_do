<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" 
  "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta charset="UTF-8">
<title>RoM</title>
</head>
<body>
<h2>login</h2>
% if error:
<p style="color: red;">{{ error }}</p>
% end

<form method="post" action="{{ get_url('/login') }}">
    <input type="hidden" name="_csrf" value="{{ csrf_token }}">
    Login: <input name="login" type="text"><br>
    Password: <input name="password" type="password"><br>
    <button type="submit">Enter</button>
</form>

</body>
</html>