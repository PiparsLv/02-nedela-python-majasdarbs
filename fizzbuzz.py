import sys

def fizz_buzz():
    
    if len(sys.argv) < 2:
        print("Kļūda: Lūdzu, norādiet skaitli N (piemēram: python fizzbuzz.py 15)")
        return

    
    try:
        n = int(sys.argv[1])
        if n < 1:
            print("Kļūda: N jābūt lielākam par 0.")
            return
    except ValueError:
        print(f"Kļūda: '{sys.argv[1]}' nav derīgs vesels skaitlis.")
        return

    rules = {3: "Fizz", 5: "Buzz", 7: "Jazz"}

    result_list = []

    # 4. Cilpa no 1 līdz N
    for i in range(1, n + 1):
        output = ""
        
        
        for divisor in rules:
            if i % divisor == 0:
                output += rules[divisor]
        
        
        if output == "":
            result_list.append(str(i))
        else:
            result_list.append(output)

    
    print(", ".join(result_list))

if __name__ == "__main__":
    fizz_buzz()