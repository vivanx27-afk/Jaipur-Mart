import java.io.*;
import java.util.*;

/** GST invoice generator. Usage: javac InvoiceService.java && echo "Mojri,2,750" | java InvoiceService JM1234567 Asha */
public class InvoiceService {
    static final double GST = 0.12;      // 12% GST, included in the listed price
    static final int FREE_SHIPPING = 1999, SHIPPING = 99;

    public static void main(String[] args) throws IOException {
        String orderId = args.length > 0 ? args[0] : "JM0000000";
        String customer = args.length > 1 ? args[1] : "Guest";
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();
        long subtotal = 0;
        sb.append("JAIPUR MART - TAX INVOICE\nOrder: ").append(orderId).append("\nCustomer: ").append(customer).append("\n");
        sb.append("-".repeat(44)).append("\n");
        for (String line; (line = in.readLine()) != null && !line.isBlank(); ) {
            String[] p = line.split(",");
            int qty = Integer.parseInt(p[1].trim());
            long price = Long.parseLong(p[2].trim()), amt = qty * price;
            subtotal += amt;
            sb.append(String.format("%-26s x%-3d Rs.%,10d%n", p[0].trim(), qty, amt));
        }
        long ship = subtotal >= FREE_SHIPPING || subtotal == 0 ? 0 : SHIPPING, total = subtotal + ship;
        long gst = Math.round(total - total / (1 + GST));
        sb.append("-".repeat(44)).append("\n");
        sb.append(String.format("%-30s Rs.%,10d%n%-30s Rs.%,10d%n%-30s Rs.%,10d%n", "Shipping", ship, "GST 12% (included)", gst, "TOTAL", total));
        System.out.print(sb);
    }
}
