public class Vowels {
​
  public static int getCount(String str) {
    int ctr = 0;
    for (char c : str.toLowerCase().toCharArray()) {
        ctr += "aeiou".contains(String.valueOf(c)) ? 1:0;
    }
    return ctr;
  }
}