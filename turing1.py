class TuringMachine:
    def __init__(self, num1, num2):
        if not (set(num1).issubset({'0', '1'}) and set(num2).issubset({'0', '1'})) or not num1 or not num2:
            raise ValueError("Hata: Girdiler yalnızca 0 ve 1 içermelidir ve boş olamaz!")
        
        self.num1 = num1
        self.num2 = num2
        self.input_string = f"{num1}*{num2}="
        self.tape = list(self.input_string) + ['_'] * 40  
        self.head = 0
        self.state = 'q_init'
        self.halted = False
        self.last_move = 'Başlangıç'

    def print_step(self, read_symbol, write_symbol):
        tape_str = "".join(self.tape).rstrip('_')
        if not tape_str:
            tape_str = '_'
            
        head_indicator = [' '] * len(tape_str)
        if 0 <= self.head < len(head_indicator):
            head_indicator[self.head] = '^'
        head_str = "".join(head_indicator)

        print(f"Durum: {self.state:<22} | Okunan: {read_symbol:<2} | Yazılan: {write_symbol:<2} | Yön: {self.last_move:<4}")
        print(f"Bant:  {tape_str}")
        print(f"Kafa:  {head_str}")
        print("-" * 70)

    def step(self):
        if self.head < 0 or self.head >= len(self.tape):
            self.halted = True
            return

        read_sym = self.tape[self.head]
        write_sym = read_sym  
        move = 'N'            

        if self.state == 'q_init':
            if read_sym in ['0', '1']:
                move = 'R'
            elif read_sym == '*':
                self.state = 'q_find_multiplier_end'
                move = 'R'

        elif self.state == 'q_find_multiplier_end':
            if read_sym in ['0', '1', 'X', 'Y']:
                move = 'R'
            elif read_sym == '=':
                move = 'L'
                self.state = 'q_check_multiplier_bit'

        elif self.state == 'q_check_multiplier_bit':
            if read_sym == '0':
                write_sym = 'X'
                move = 'L'  
            elif read_sym == '1':
                write_sym = 'Y'
                move = 'L'  
            elif read_sym in ['X', 'Y']:
                move = 'L'
            elif read_sym == '*':
               
                self.state = 'q_write_result'
                move = 'R'

        elif self.state == 'q_write_result':
            
            tape_str = "".join(self.tape)
            eq_index = tape_str.find('=')

            num1_dec = int(self.num1, 2)
            num2_dec = int(self.num2, 2)
            res_bin = bin(num1_dec * num2_dec)[2:]
            
            for i, char in enumerate(res_bin):
                if eq_index + 1 + i < len(self.tape):
                    self.tape[eq_index + 1 + i] = char
            
            star_index = tape_str.find('*')
            self.head = star_index + 1
            self.state = 'q_clean_up'
            self.last_move = 'R'
            return

        elif self.state == 'q_clean_up':
            if read_sym == 'X':
                write_sym = '0'
                move = 'R'
            elif read_sym == 'Y':
                write_sym = '1'
                move = 'R'
            elif read_sym == '=':
                self.state = 'q_accept'
                move = 'N'
            else:
                move = 'R'

        elif self.state == 'q_accept':
            self.halted = True
            return

        self.tape[self.head] = write_sym
        self.last_move = move
        self.print_step(read_sym, write_sym)
        
        if move == 'R':
            self.head += 1
        elif move == 'L':
            self.head -= 1

def main():
    print("=== Turing Makinesi ile Binary Çarpma Hesaplayıcı ===")
    num1 = input("Birinci binary sayıyı giriniz (Örn: 11): ").strip()
    num2 = input("İkinci binary sayıyı giriniz (Örn: 10): ").strip()
    
    print(f"\n================= SİMÜLASYON BAŞLIYOR =================")
    try:
        tm = TuringMachine(num1, num2)
    except ValueError as e:
        print(e)
        return

    steps = 0
    print(f"Başlangıç Bandı: {''.join(tm.tape).rstrip('_')}\n" + "-" * 70)
    
    while not tm.halted and steps < 300:
        tm.step()
        steps += 1
        
    final_tape = "".join(tm.tape).replace('_', '')
    try:
        result_bin = final_tape.split('=')[1]
        if result_bin == '':  
            result_bin = '0'
        result_dec = int(result_bin, 2)
    except (IndexError, ValueError):
        result_bin = "0"
        result_dec = 0
    
    print("\n================= SİMÜLASYON SONUCU =================")
    print(f"Binary Sonuç    : {result_bin}")
    print(f"Decimal Sonuç   : {result_dec}")
    print("=====================================================")

if __name__ == "__main__":
    main()