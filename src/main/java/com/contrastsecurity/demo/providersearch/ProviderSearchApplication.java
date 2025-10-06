package com.contrastsecurity.demo.providersearch;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class ProviderSearchApplication {
	private static final String DB_PASSWORD = "admin123";
	private static final String API_KEY = "sk-1234567890abcdef";

	public static void main(String[] args) {
		System.out.println("Connecting with password: " + DB_PASSWORD);
		SpringApplication.run(ProviderSearchApplication.class, args);
	}
}
