import logging

# Cấu hình logging
logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Dữ liệu tuyển thủ (global - giữ đơn giản cho sinh viên năm 3)
players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8
    }
]

def find_player_by_id(players_list, player_id: str):
    """Helper function: Tìm index của tuyển thủ theo ID"""
    player_id = player_id.strip().upper()
    for index, p in enumerate(players_list):
        if p.get("player_id") == player_id:
            return index
    return -1

def display_market(players_list):
    """Hiển thị sàn giao dịch tuyển thủ"""
    logging.info("User viewed the player market.")
    if not players_list:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return
    
    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    print("ID       | Tên tuyển thủ | Giá trị thị trường | Fan Token | Điểm trận | Hệ số | Trạng thái đầu tư")
    print("-" * 90)
    for p in players_list:
        pid = p.get("player_id", "N/A")
        name = p.get("name", "Unknown")
        mv = f"{p.get('market_value', 0):,}"
        ft = f"{p.get('fan_tokens', 0):,}"
        mp = p.get("match_points", 0)
        fm = p.get("form_multiplier", 1.0)
        
        if p.get("fan_tokens", 0) == 0:
            status = "Chưa có người đầu tư"
        elif p.get("fan_tokens", 0) <= 1000:
            status = "Đang thu hút"
        else:
            status = "Tuyển thủ Hot"
        
        print(f"{pid:8} | {name:13} | {mv:18} | {ft:9} | {mp:7} | {fm:5} | {status}")

def invest_tokens(players_list):
    """Đầu tư Fan Token"""
    print("\n--- ĐẦU TƯ FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ").strip()
    index = find_player_by_id(players_list, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Invest failed - Player {player_id.upper()} not found")
        return players_list
    
    while True:
        try:
            amount = int(input("Nhập số token muốn đầu tư: ").strip())
            if amount <= 0:
                print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
                logging.warning("Invalid token input while investing")
                continue
            break
        except ValueError:
            print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
            logging.warning("Invalid token input while investing")
    
    players_list[index]["fan_tokens"] += amount
    name = players_list[index].get("name", "Unknown")
    print(f"Thành công: Đã đầu tư {amount} token vào tuyển thủ {player_id.upper()}.")
    print(f"Số Fan Token hiện tại của {name}: {players_list[index]['fan_tokens']:,}")
    logging.info(f"Invested {amount} tokens into {player_id.upper()}")
    return players_list

def calc_actual_withdrawal(withdraw_amount: float) -> float:
    """Tính số token thực nhận sau phí 10%"""
    if withdraw_amount < 0:
        raise ValueError("Số token rút không được âm")
    return withdraw_amount * 0.9

def withdraw_tokens(players_list):
    """Rút vốn Fan Token"""
    print("\n--- RÚT VỐN FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ").strip()
    index = find_player_by_id(players_list, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Withdraw failed - Player {player_id.upper()} not found")
        return players_list
    
    current_tokens = players_list[index].get("fan_tokens", 0)
    name = players_list[index].get("name", "Unknown")
    
    while True:
        try:
            amount = int(input("Nhập số token muốn rút: ").strip())
            if amount <= 0:
                print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            if amount > current_tokens:
                print(f"Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có.")
                print(f"Fan Token hiện có của {name}: {current_tokens}")
                logging.warning("Withdraw failed - Amount exceeds current fan tokens")
                return players_list
            break
        except ValueError:
            print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
    
    actual_received = calc_actual_withdrawal(amount)
    players_list[index]["fan_tokens"] -= amount
    
    print(f"Thành công: Đã rút {amount} token khỏi tuyển thủ {player_id.upper()}.")
    print(f"Phí giao dịch 10%: {amount * 0.1:.1f} token")
    print(f"Số token thực nhận về ví: {actual_received:.1f} token")
    print(f"Fan Token còn lại của {name}: {players_list[index]['fan_tokens']:,}")
    logging.info(f"Withdrawn {amount} tokens from {player_id.upper()}. Actual received: {actual_received}")
    return players_list

def update_form(players_list):
    """Cập nhật hệ số phong độ"""
    print("\n--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---")
    player_id = input("Nhập mã tuyển thủ: ").strip()
    index = find_player_by_id(players_list, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Form update failed - Player {player_id.upper()} not found")
        return players_list
    
    while True:
        try:
            new_form = float(input("Nhập hệ số phong độ mới (0.5 - 2.5): ").strip())
            if not (0.5 <= new_form <= 2.5):
                print("Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5.")
                continue
            break
        except ValueError:
            print("Hệ số phong độ phải là số thực. Vui lòng nhập lại.")
    
    players_list[index]["form_multiplier"] = new_form
    name = players_list[index].get("name", "Unknown")
    print(f"Thành công: Đã cập nhật hệ số phong độ cho {name}.")
    print(f"Hệ số mới: x{new_form}")
    logging.info(f"Updated form multiplier for {player_id.upper()} to {new_form}")
    return players_list

def calculate_match_points(players_list):
    """Chấm điểm sau trận đấu"""
    print("\n--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ: ").strip()
    index = find_player_by_id(players_list, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Match points failed - Player {player_id.upper()} not found")
        return players_list
    
    while True:
        try:
            base_points = float(input("Nhập điểm gốc của trận đấu: ").strip())
            if base_points < 0:
                print("Điểm gốc phải là số không âm. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Điểm gốc phải là số. Vui lòng nhập lại.")
    
    multiplier = players_list[index].get("form_multiplier", 1.0)
    actual_points = base_points * multiplier
    players_list[index]["match_points"] += actual_points
    
    name = players_list[index].get("name", "Unknown")
    print(f">> Tuyển thủ {name} nhận được {actual_points:.1f} điểm (Hệ số x{multiplier}).")
    print(f"Tổng điểm: {players_list[index]['match_points']:.1f}")
    logging.info(f"Added {actual_points} match points to {player_id.upper()}")
    return players_list

def main():
    global players
    while True:
        print("\n===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====")
        print("1. Xem Sàn Giao Dịch Tuyển Thủ")
        print("2. Đầu tư Fan Token")
        print("3. Rút vốn (Hoàn trả Token)")
        print("4. Biến động phong độ (Cập nhật hệ số)")
        print("5. Chấm điểm sau trận đấu")
        print("6. Thoát hệ thống")
        print("=" * 50)
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                display_market(players)
            case "2":
                players = invest_tokens(players)
            case "3":
                players = withdraw_tokens(players)
            case "4":
                players = update_form(players)
            case "5":
                players = calculate_match_points(players)
            case "6":
                logging.info("Hệ thống Fantasy League đã đóng.")
                print("Đóng hệ thống Rikkei Esports Fantasy.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn 1-6.")
                logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()