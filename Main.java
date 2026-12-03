import java.util.Arrays;
import java.util.Scanner;

public class Main {

Scanner myScanner;

int rows;
int cols;

int trueRows;
int trueCols;

    public static void main(String[] args){

        Scanner myScanner = new Scanner(System.in);

        System.out.println("Enter the number of rows");
        int rows = myScanner.nextInt();

        System.out.println("Enter the number of cols");
        int cols = myScanner.nextInt();

        int trueRows = rows + 1;
        int trueCols = cols + 2;

        int[][] game = new int[trueRows][trueCols];

        for(int j = 1; j < cols; j++){
            if(j % 2 == 0){
             game[1][j] = 1;
            }
        }

        for(int i = 1; i < trueRows; i++){
            for(int j = 1; j < trueCols - 1; j++ ){
                int one = game[i-1][j-1];
                int two = game[i-1][j];
                int three = game[i-1][j+1];
                int four = game[i][j-1];

                int sum = one + two + three + four;

                if(sum % 2 == 0){
                    game[i][j] = 1;
                }

            }
        }

        for(int i = 1; i < game.length; i++){
            for(int j = 1; j < game[i].length-1; j++){
                System.out.print(game[i][j]+ " ");
            }
            System.out.println();
        }
    }




}