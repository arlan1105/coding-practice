public class SquareDigit {
  public int squareDigits(int n) {
    String num = "";
    while (n > 0) {
      int digit = n % 10;
      int squared = digit*digit;
      num = squared+num;
      n /= 10;
      
    }
    return num.isEmpty() ? 0 :Integer.parseInt(num);
  }
}