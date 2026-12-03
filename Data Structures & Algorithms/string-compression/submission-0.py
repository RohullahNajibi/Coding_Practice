class Solution:
    def compress(self, chars: List[str]) -> int:
        read = 0
        write = 0 

        while read < len(chars):
            count = 1
            while read < len(chars) - 1 and chars[read] == chars[read + 1]:
                read += 1
                count += 1
            chars[write] = chars[read]
            write += 1
            read += 1

            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
        return write 
            