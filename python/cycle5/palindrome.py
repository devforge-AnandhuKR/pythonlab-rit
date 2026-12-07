def palindrome(s):
	rs = s[::-1]
	if(rs == s):
		return True
	else:
		return False
