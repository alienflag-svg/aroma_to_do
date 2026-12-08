<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" 
  "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta charset="UTF-8">
<title>{{title}}</title>
<style type="text/css">
	body {}
	.tools span {font-size:smaller; color:grey;}
	.toollike {font-size:bigger; font-variant:small-caps;}
	.toollike a {font-size: x-large;}
	.toollike span { color:grey;}
	.tools {text-align:  right;}
	.tool {background: none; color: blue;  cursor: pointer; font-variant:small-caps;}
	.item {font-size:larger;}
	.item span {font-size:larger;}
	.record {border:1px solid grey; text-aling:right; margin:5px; padding:2px; width:99%; background:#f2fff5;}
	.item0 span {color:black;}
	.item1 span {color:green; text-decoration:line-through;}
	.item2 span {color:black; text-decoration:line-through;}
	.item3 span {color:red; text-decoration:line-through;}
	.item10 span {color:black; font-weight:bold;}
	.item15 span {color:red; font-weight:bold;}
	h4 {font-weight:normal; font-variant:small-caps;}
	h4 select {font-variant:small-caps;}
</style>
</head>
<body>
% if user:
<h4>{{h}}. User:&nbsp;<b>{{ user }}</b>&nbsp;(<a href="{{ get_url('/logout') }}">logout</a>). Base:&nbsp;{{!changebase}}.</h4>
<p class="toollike"></p>
<p class="toollike"><a href="{{ get_url('/create') }}">Add record</a> <span>or view: 
<a href="{{ get_url('main', page = page, status=0, go=go) }}">waiting</a> 
<a href="{{ get_url('main', status=1, page=page, go=go) }}">completed</a> 
<a href="{{ get_url('main', status=2, page=page, go=go) }}">canceled</a> 
<a href="{{ get_url('main', status=3, page=page, go=go) }}">failed</a>
<a href="{{ get_url('main', status=0, page=page, go=go, term='delayed') }}">delayed</a>  
<a href="{{ get_url('main', page=page) }}">all</a>
</span></p>
%from datetime import date
%for record in records:
	<div class="record">
	%timedif = (date.fromisoformat(record[1])-date.today()).days
	%cl = record[3]
	%if record[3]==0 and timedif<5: 
	%	cl=10
	%end
	%if record[3]==0 and timedif<1: 
	%	cl=15
	%end
	<div class="item item{{cl}}"><span> <a href="{{ get_url('edit', id=record[0]) }}">{{record[1]}}</a>: {{record[2]}} </span></div>
	   <div class="tools"><span>
	   <button class="tool complete" data-name="{{ record[0] }}">complete</button>
	   <button class="tool cancel" data-name="{{ record[0] }}">cancel</button>
	   <button class="tool fail" data-name="{{ record[0] }}">fail</button>
	   <button class="tool delete" data-name="{{ record[0] }}">delete</button></span>
	   </div>
	</div>
%end
<p class="toollike"><span>GO: 
<a href="{{ get_url('main', page=back, status=status, go=go) }}">back</a> 
<a href="{{ get_url('main', page=fort, status=status, go=go) }}">forward</a> 
<a href="{{ get_url('main', page=page, status=status, go=now) }}">now</a> 
<a href="{{ get_url('main', page=page, status=status) }}">all</a> 
</span></p>
%else:
<script>window.location = '{{ get_url('/logout') }}';</script>
% end

<script>
function createAndSendForm(button) {
    if(confirm("Confirm the action: "+button.innerText+"?"))
	{
		// Создаём форму
		var form = document.createElement('form');
		form.method = 'POST';
    
		// Получаем значение в зависимости от подкласса кнопки
		var action = button.classList.contains('complete') ? 'complete' :
                 button.classList.contains('cancel') ? 'cancel' :
                 button.classList.contains('fail') ? 'fail' : 
				 button.classList.contains('delete') ? 'delete' :'/default';
                    
		form.action = '{{ get_url('status') }}';

		// Добавляем скрытое поле с значением name нажатой кнопки
		var input1 = document.createElement('input');
		input1.type = 'hidden';
		input1.name = 'id';
		input1.value = button.getAttribute('data-name');  // Значение, передаваемое с кнопки
		form.appendChild(input1);
	
		var input2 = document.createElement('input');
		input2.type = 'hidden';
		input2.name = 'action';
		input2.value = action;  // Значение в зависимости от подкласса кнопки
		form.appendChild(input2);
	
		var input3 = document.createElement('input');
		input3.type = 'hidden';
		input3.name = '_csrf';
		input3.value = '{{ csrf_token }}';  
		form.appendChild(input3);
    

		// Добавляем форму в body (она будет скрыта)
		document.body.appendChild(form);

		// Отправляем форму
		form.submit();	
		return true;
	
	}
		
	return false;

}

window.onload = function () {
  document.querySelectorAll('.tool').forEach(function(button) {
    button.onclick = function() {
      createAndSendForm(button);
    };
  });
}


// Обновлять страницу каждые n секунд
var refreshInterval = 600; // Интервал в секундах
setTimeout(function() {location.reload(true);}, refreshInterval * 1000);

</script>

</body>
</html>
