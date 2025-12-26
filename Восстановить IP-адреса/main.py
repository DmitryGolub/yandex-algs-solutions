def restore_ip_addresses(s: str) -> list[str]:
    """
    Вернуть все IPv4, которые после удаления точек дают строку s.
    Примеры:
      "25525511135" -> ["255.255.11.135", "255.255.111.35"]
      "0000"        -> ["0.0.0.0"]
      "101023"      -> ["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"]
    """
    n = len(s)
    if n < 4 or n > 12:
        return []
    
    res = []
    
    def valid(seg: str) -> bool:
        # число 0..255 без лидирующих нулей
        if not seg or len(seg) > 3:
            return False
        if len(seg) > 1 and seg[0] == '0':
            return False
        return int(seg) <= 255
    
    def backtrack(start: int, parts: list[str]):
        # Если собрали 4 части и использовали всю строку — добавляем результат
        if len(parts) == 4:
            if start == n:
                res.append(".".join(parts))
            return
        
        # Пробуем взять 1, 2 или 3 символа для следующей части
        for length in range(1, 4):
            if start + length > n:
                break
            
            segment = s[start:start + length]
            if valid(segment):
                backtrack(start + length, parts + [segment])
    
    backtrack(0, [])
    return res