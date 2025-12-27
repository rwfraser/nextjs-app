import { PrismaClient, ComponentType, Status } from '@prisma/client';
import * as fs from 'fs';
import * as path from 'path';
import 'dotenv/config'; // Loads .env from the root

// Check if the variable is actually loaded
if (!process.env.DATABASE_URL) {
  console.error("❌ ERROR: DATABASE_URL is not defined in your environment.");
  process.exit(1);
}

const prisma = new PrismaClient()


async function main() {
  console.log("💎 Seeding jewelry components...");

  // Use upsert so you can run this script 100 times without errors
  const component = await prisma.component.upsert({
    where: { id: 'initial-hook-1' }, // A unique identifier
    update: {}, // If it exists, do nothing
    create: {
      id: 'initial-hook-1',
      name: "14k Gold French Hook",
      type: "SETTING",
      material: "14k Gold",
      supplierUrl: "https://example.com/hooks",
      costPerUnit: 4.50,
      stockLevel: 100,
    },
  });

  console.log(`✅ Seeded: ${component.name}`);
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });