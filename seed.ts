import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

async function main() {
  const earringHook = await prisma.component.create({
    data: {
      name: "14k Gold French Hook",
      type: "SETTING",
      material: "14k Gold",
      supplierUrl: "https://example-supplier.com/hooks",
      costPerUnit: 4.50,
      stockLevel: 100,
      reorderPoint: 20,
    },
  })

  console.log("Created component:", earringHook.name)
}

main()
  .catch((e) => console.error(e))
  .finally(async () => await prisma.$disconnect())