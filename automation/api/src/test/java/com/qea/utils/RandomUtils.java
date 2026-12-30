package com.qea.utils;

import java.util.UUID;

public final class RandomUtils {
    private RandomUtils() {}

    public static String generateUUID() {
        return UUID.randomUUID().toString();
    }

    public static String generateEmail() {
        return "qa+" + generateUUID() + "@example.invalid";
    }
}
