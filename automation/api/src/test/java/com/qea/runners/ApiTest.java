package com.qea.runners;

import com.intuit.karate.Results;
import com.intuit.karate.Runner;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class ApiTest {
    @Test
    void runSuite() {
        int threads = Integer.parseInt(System.getProperty("threads", "1"));
        assertTrue(threads > 0, "threads debe ser positivo");
        Results results = Runner.path("classpath:features")
                .outputJunitXml(true)
                .parallel(threads);
        assertEquals(0, results.getFailCount(), results::getErrorMessages);
        assertTrue(results.getScenariosTotal() > 0, "El filtro no seleccionó escenarios");
    }
}
