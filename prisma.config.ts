import { defineConfig } from "prisma/config";
import "dotenv/config";

export default defineConfig({
  schema: "prisma/schema.prisma",
  migrations: {
    path: "prisma/migrations",
    // This tells Prisma to use tsx to run your seed file
    seed: "tsx prisma/seed.ts", 
  },
  datasource: {
    // For migrations/CLI, we point this specifically to the Direct URL
    url: process.env.DIRECT_URL, 
  },
});