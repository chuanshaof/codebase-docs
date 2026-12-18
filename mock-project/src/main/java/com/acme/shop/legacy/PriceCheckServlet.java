package com.acme.shop.legacy;

import static com.acme.shop.util.Money.round;

import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.math.BigDecimal;

/** Pre-Spring price check page, still mapped in web.xml. */
public class PriceCheckServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp) throws IOException {
        BigDecimal price = new BigDecimal(req.getParameter("price"));
        resp.getWriter().write(round(price).toPlainString());
    }
}
