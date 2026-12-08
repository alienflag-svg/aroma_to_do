<select class="bases" id="baseSelector">
%for item in bases:
	%if item[0]==base:
		<option value="{{ item[0] }}" selected>{{ item[0] }}</option>
	%else:
		<option value="{{ item[0] }}">{{ item[0] }}</option>
	%end
%end
</select>

<script>
  document.getElementById('baseSelector').addEventListener('change', function() {
    if (this.value) {
      window.location.href = "{{ get_url('/changebase') }}" + "?basename="+this.value;
    }
  });
</script>