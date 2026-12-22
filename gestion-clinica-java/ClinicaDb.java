import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

final class ClinicaDb {
    private static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException("Falta configurar " + name);
        }
        return value;
    }

    static Connection connect() throws SQLException {
        String host = System.getenv().getOrDefault("CLINICA_DB_HOST", "localhost");
        String name = System.getenv().getOrDefault("CLINICA_DB_NAME", "dbtest");
        String url = "jdbc:mysql://" + host + ":3306/" + name + "?serverTimezone=UTC";
        return DriverManager.getConnection(url, required("CLINICA_DB_USER"),
                                          required("CLINICA_DB_PASSWORD"));
    }
}
