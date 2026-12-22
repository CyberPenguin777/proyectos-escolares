import java.util.Scanner;

public class GaussJordan {

    // Clase Fracción
    static class Fraccion {
        long numerador;
        long denominador;

        public Fraccion(long num, long den) {
            if (den == 0)
                throw new ArithmeticException("Denominador no puede ser cero.");
            long mcd = mcd(Math.abs(num), Math.abs(den));
            numerador = num / mcd;
            denominador = den / mcd;
            if (denominador < 0) {
                numerador = -numerador;
                denominador = -denominador;
            }
        }

        public static long mcd(long a, long b) {
            while (b != 0) {
                long t = b;
                b = a % b;
                a = t;
            }
            return a;
        }

        public Fraccion sumar(Fraccion f) {
            long num = this.numerador * f.denominador + f.numerador * this.denominador;
            long den = this.denominador * f.denominador;
            return new Fraccion(num, den);
        }

        public Fraccion restar(Fraccion f) {
            long num = this.numerador * f.denominador - f.numerador * this.denominador;
            long den = this.denominador * f.denominador;
            return new Fraccion(num, den);
        }

        public Fraccion multiplicar(Fraccion f) {
            return new Fraccion(this.numerador * f.numerador, this.denominador * f.denominador);
        }

        public Fraccion dividir(Fraccion f) {
            return new Fraccion(this.numerador * f.denominador, this.denominador * f.numerador);
        }

        public double toDouble() {
            return (double) numerador / denominador;
        }

        @Override
        public String toString() {
            return numerador + "/" + denominador;
        }
    }

    public static Fraccion convertirADobleFraccion(double valor) {
        final double TOLERANCIA = 1.0E-10;
        long denominador = 1;
        while (Math.abs(valor * denominador - Math.round(valor * denominador)) > TOLERANCIA && denominador < 1000000) {
            denominador++;
        }
        long numerador = Math.round(valor * denominador);
        return new Fraccion(numerador, denominador);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Ingrese el número de incógnitas: ");
        int n = sc.nextInt();

        Fraccion[][] A = new Fraccion[n][n + 1];

        // Ingreso con formato guiado
        System.out.println("\nIngrese los coeficientes y el término independiente para cada ecuación:");
        for (int i = 0; i < n; i++) {
            System.out.printf("\nEcuación %d:%n", i + 1);
            for (int j = 0; j <= n; j++) {
                if (j < n) {
                    System.out.printf("Coeficiente x%d: ", j + 1);
                } else {
                    System.out.print("Término independiente: ");
                }
                double valor = sc.nextDouble();
                A[i][j] = convertirADobleFraccion(valor);
            }
        }

        // Gauss-Jordan
        for (int i = 0; i < n; i++) {
            Fraccion pivote = A[i][i];
            for (int j = 0; j <= n; j++) {
                A[i][j] = A[i][j].dividir(pivote);
            }
            for (int k = 0; k < n; k++) {
                if (k != i) {
                    Fraccion factor = A[k][i];
                    for (int j = 0; j <= n; j++) {
                        A[k][j] = A[k][j].restar(factor.multiplicar(A[i][j]));
                    }
                }
            }
        }

        // Resultados
        System.out.println("\nResultados:");
        for (int i = 0; i < n; i++) {
            System.out.printf("x%d = %s ≈ %.6f%n", i + 1, A[i][n], A[i][n].toDouble());
        }
    }
}