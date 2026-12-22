import java.sql.Connection;
import java.sql.SQLException;

public class TestConnection {
    public static void main(String[] args) {
        try (Connection db = ClinicaDb.connect()) {
            System.out.println("Conexión a MySQL establecida.");
        } catch (IllegalStateException e) {
            System.err.println(e.getMessage());
            System.exit(1);
        } catch (SQLException e) {
            System.err.println("Revisa MySQL, el controlador y las variables de conexión.");
            System.exit(1);
        }
    }
}
