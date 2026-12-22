import java.util.Scanner;

public class GaussSeidel {

    // Clase interna para manejar fracciones
    static class Fraccion {
        long num, den;

        public Fraccion(long n, long d) {
            if (d == 0)
                throw new ArithmeticException("Denominador no puede ser cero.");
            long mcd = mcd(Math.abs(n), Math.abs(d));
            num = n / mcd;
            den = d / mcd;
            if (den < 0) {
                num = -num;
                den = -den;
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
            long n = this.num * f.den + f.num * this.den;
            long d = this.den * f.den;
            return new Fraccion(n, d);
        }

        public Fraccion restar(Fraccion f) {
            long n = this.num * f.den - f.num * this.den;
            long d = this.den * f.den;
            return new Fraccion(n, d);
        }

        public Fraccion multiplicar(Fraccion f) {
            return new Fraccion(this.num * f.num, this.den * f.den);
        }

        public Fraccion dividir(Fraccion f) {
            return new Fraccion(this.num * f.den, this.den * f.num);
        }

        public double toDouble() {
            return (double) num / den;
        }

        @Override
        public String toString() {
            return num + "/" + den;
        }
    }

    // Este método debe ir fuera del main
    public static Fraccion convertirADobleFraccion(double valor) {
        final double TOLERANCIA = 1.0E-10;
        long den = 1;
        while (Math.abs(valor * den - Math.round(valor * den)) > TOLERANCIA && den < 1000000) {
            den++;
        }
        long num = Math.round(valor * den);
        return new Fraccion(num, den);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Ingrese el número de incógnitas: ");
        int n = sc.nextInt();

        Fraccion[][] A = new Fraccion[n][n];
        Fraccion[] b = new Fraccion[n];

        System.out.println("\nIngrese los coeficientes y el término independiente para cada ecuación:");
        for (int i = 0; i < n; i++) {
            System.out.printf("\nEcuación %d:%n", i + 1);
            for (int j = 0; j < n; j++) {
                System.out.printf("Coeficiente x%d: ", j + 1);
                A[i][j] = convertirADobleFraccion(sc.nextDouble());
            }
            System.out.print("Término independiente: ");
            b[i] = convertirADobleFraccion(sc.nextDouble());
        }

        System.out.print("\nIngrese el número de iteraciones: ");
        int iteraciones = sc.nextInt();

        Fraccion[] x = new Fraccion[n];
        for (int i = 0; i < n; i++) {
            x[i] = new Fraccion(0, 1);
        }

        for (int it = 0; it < iteraciones; it++) {
            for (int i = 0; i < n; i++) {
                Fraccion suma = new Fraccion(0, 1);
                for (int j = 0; j < n; j++) {
                    if (j != i) {
                        suma = suma.sumar(A[i][j].multiplicar(x[j]));
                    }
                }
                Fraccion numerador = b[i].restar(suma);
                x[i] = numerador.dividir(A[i][i]);
            }
        }

        System.out.println("\nResultado después de " + iteraciones + " iteraciones:");
        for (int i = 0; i < n; i++) {
            System.out.printf("x%d = %s ≈ %.6f%n", i + 1, x[i], x[i].toDouble());
        }

        sc.close();
    }
}