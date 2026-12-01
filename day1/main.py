

def main():
	with open("input-1.txt", "r") as file:
		content = file.read().split('\n')
		count_map = {}
		
		for i in content:
			if i not in count_map:
				count_map[i] = 1
			else:
				count_map[i] += 1
			
		content = set(content)
		content.remove('')
		content = sorted(content, key=lambda n:count_map[n], reverse = True)
		print(content[-3])
		print(int(content[-1]) * int(content[-2]) * int(content[-3]))
if __name__ == "__main__":
	main()
