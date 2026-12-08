<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" 
  "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta charset="UTF-8">
<title>RoM</title>
<style type="text/css">
	.toollike {font-size:bigger; font-variant:small-caps;}
	.toollike a {font-size: x-large;}
	input {font-variant:small-caps; font-size:xx-large;}
	textarea {font-size:xx-large;}
</style>
</head>
<body>
<form action="{{ action }}" method="POST" accept-charset="UTF-8"> 
	<input type="hidden" name="_csrf" value="{{ csrf_token }}">
	<input type="hidden" name="user" value="{{ user }}">
	<br><input type="date" name="date" value="{{ value }}">
	<br><textarea name="content" rows="5" cols="50" placeholder="Следующий шаг">{{ textarea }}</textarea>
	<br><input type="submit" value="make">
</form>
<p class="toollike"><a href="{{ get_url('main') }}">Вернуться</a></p>
</body>
</html>